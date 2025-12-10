#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path
import subprocess
import os

"""
build-e1039-container

Read an environment setup script, an install script, and a run script, then write them
into a single .def file with appropriate section headers.

Usage:
    ./build-e1039-container setup.sh install.sh run.sh -o container.def
"""


SECTION_HEADERS = {
        "setup": "%environment",
        "install": "%post",
        "run": "%runscript",
}


def read_text(path: Path) -> str:
        try:
                return path.read_text(encoding="utf-8")
        except Exception as e:
                print(f"Error reading '{path}': {e}", file=sys.stderr)
                sys.exit(2)


def write_def(output: Path, env_path: Path, install_path: Path, run_path: Path, overwrite: bool, files = None):
        if output.exists() and not overwrite:
                print(f"Error: output file '{output}' exists; use --force to overwrite.", file=sys.stderr)
                sys.exit(3)

        


        parts = []
        parts.append("Bootstrap: localimage\n")

        # locate this script and try to find a nearby .sif image dynamically
        script_dir = Path(__file__).resolve().parent
        sif_path = None
        for pattern in ("*base-env.sif","*base.sif"):
            matches = list(script_dir.glob(pattern))
            if matches:
                sif_path = matches[0].resolve()
                break

        if sif_path is not None:
            parts.append(f"From: {sif_path}\n\n")
        else:
            print(f"No local .sif image found in {script_dir}; trying to build base image.")
            existing_def = script_dir / "darkquest-base-env.def"
            # ensure we have a def file path to pass to apptainer
            tmp_def = existing_def
            if existing_def.exists():
                # reuse existing .def (build will produce a .sif alongside it)
                sif_path = existing_def.with_suffix(".sif")
            else:
                print("Error: no definition file found; cannot build base image.", file=sys.stderr)
                sys.exit(5)
                

            try:
                subprocess.run(["apptainer", "build", str(sif_path), str(tmp_def)], check=True)
            except FileNotFoundError:
                print("Error: 'apptainer' not found in PATH; cannot build base image.", file=sys.stderr)
                sys.exit(5)
            except subprocess.CalledProcessError as e:
                print(f"Error building base image: {e}", file=sys.stderr)
                sys.exit(5)

            sif_path = sif_path.resolve()
            parts.append(f"From: {sif_path}\n\n")

        parts.append(f"# Auto-generated .def file\n")

        parts.append("%files\n")
        parts.append(f"\t{run_path} /analysis/run\n")

        if files is not None:
                for file in files:
                        file_path = Path(file).resolve()
                        if not file_path.exists():
                                print(f"Warning: file '{file_path}' does not exist; skipping.", file=sys.stderr)
                                continue
                        parts.append(f"\t{file_path} /analysis/\n")
        else:
                parts.append(f"\t./* /analysis/\n")
        default_env_txt = read_text(Path(f"{script_dir}/default-env.sh"))
        env_txt = read_text(env_path)
        install_txt = read_text(install_path)


        parts.append(f"{SECTION_HEADERS['setup']}\n")
        parts.append('\n'.join(['\t' + line for line in default_env_txt.splitlines()])+"\n")
        parts.append('\n'.join(['\t' + line for line in env_txt.splitlines()]) + "\n\n")

        parts.append(f"{SECTION_HEADERS['install']}\n")
        parts.append('\n'.join(['\t' + line for line in default_env_txt.splitlines()])+"\n")
        parts.append('\n'.join(['\t' + line for line in env_txt.splitlines()]) + "\n")
        parts.append('\n'.join(['\t' + line for line in install_txt.splitlines()]) + "\n")
        parts.append("\tchmod +x /analysis/run\n\n")


        parts.append(f"{SECTION_HEADERS['run']}\n")

        parts.append("\t/analysis/run $@\n")

        try:
                output.write_text("".join(parts), encoding="utf-8")
        except Exception as e:
                print(f"Error writing '{output}': {e}", file=sys.stderr)
                sys.exit(4)


def parse_args():
        script_dir = Path(__file__).resolve().parent
        p = argparse.ArgumentParser(
                description="Combine environment/install/run scripts into an Apptainer .def file."
        )
        p.add_argument("-e", "--environment", default=f"{script_dir}/default-env.sh", help="Path to environment setup script to append to the default")
        p.add_argument("-i", "--install", default=f"{script_dir}/default-install.sh", help="Path to build and install script")
        p.add_argument("-r", "--run", default=f"{script_dir}/default-run.sh", help="Path to run script")
        p.add_argument(
                "-o",
                "--output",
                default=os.path.basename(os.getcwd()) + ".def",
                help="Output .def file (default: dirname.def)",
        )
        p.add_argument(
                "-f",
                "--force",
                action="store_true",
                help="Overwrite output file if it exists",
        )
        p.add_argument(
                "-b",
                "--build",
                action="store_true",
                help="Build apptainer image after creating the .def file",
        )
        p.add_argument("files",nargs="*",help="List of all files to be copied into the container. If no argument is given, all files in the current directory will be copied.")
        return p.parse_args()


def main():
        args = parse_args()

        env_path = Path(args.environment) 
        install_path = Path(args.install)
        run_path = Path(args.run)
        out_path = Path(args.output)

        for p in (env_path, install_path):
                if not p.exists():
                        print(f"Error: input file '{p}' does not exist.", file=sys.stderr)
                        sys.exit(1)
                if not p.is_file():
                        print(f"Error: '{p}' is not a file.", file=sys.stderr)
                        sys.exit(1)

        

        write_def(out_path, env_path, install_path, run_path, args.force, args.files)
        print(f"Wrote {out_path}")
        if args.build:
                try:
                        if out_path.with_suffix(".sif").exists() and not args.force:
                                print(f"Error: output image '{out_path.with_suffix('.sif')}' exists; use --force to overwrite.", file=sys.stderr)
                                sys.exit(5)
                        if out_path.with_suffix(".sif").exists() and args.force:
                                os.remove(out_path.with_suffix(".sif"))
                        subprocess.run(["apptainer", "build", "--force", out_path.with_suffix(".sif"), out_path], check=True)
                        print(f"Built {out_path.with_suffix('.sif')}")
                except FileNotFoundError:
                        print("Error: 'apptainer' not found in PATH; cannot build image.", file=sys.stderr)
                        sys.exit(6)
                except subprocess.CalledProcessError as e:
                        print(f"Error building image: {e}", file=sys.stderr)
                        sys.exit(7)


if __name__ == "__main__":
        main()