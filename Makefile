build: darkquest-base-env.def clean
	apptainer build --force darkquest-base-env.sif darkquest-base-env.def

clean:
	rm -f darkquest-base-env.sif

