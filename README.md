# DarkQuest Analysis Environment

This builds an Apptainer image that can be used as a base for DarkQuest analyses, and does not require CVMFS to be mounted in the container. The build.py script can be used to generate image files for specific analysis workflows, and incorporates a default build and environment setup script. You will need to provide a run script, as well as any additional configuration steps.

Example:

```shell
build-e1039-container.py [-h] [-e ENVIRONMENT] [-i INSTALL] [-r RUN]
                                [-o OUTPUT] [-f] [-b]

Combine environment/install/run scripts into an Apptainer .def file.

options:
  -h, --help            show this help message and exit
  -e ENVIRONMENT, --environment ENVIRONMENT
                        path to environment setup script to append to default
  -i INSTALL, --install INSTALL
                        path to build and install script
  -r RUN, --run RUN     path to run script
  -o OUTPUT, --output OUTPUT
                        output .def file (default: dirname.def)
  -f, --force           overwrite output file if it exists
  -b, --build           build apptainer image after creating the .def file
```
The repository includes default environment, build/install, and run scripts. The default install script and run scripts will be **overwritten** by the `-i` or `-r` options respectively, while the contents of the environment script specified with `-e` will be **appended** to the contents of `default-env.sh`. 
