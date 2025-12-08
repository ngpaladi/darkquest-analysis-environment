build: darkquest-base-env.def clean
	apptainer build --force darkquest-base-env.sif darkquest-base-env.def
	mkdir -p bin/
	cp build-e1039-container.py bin/build-e1039-container
	chmod +x bin/build-e1039-container

clean:
	rm -f darkquest-base-env.sif bin

