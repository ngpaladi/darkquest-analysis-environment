# DarkQuest Analysis Environment

This builds an Apptainer image that can be used as a base for DarkQuest analyses, and does not require CVMFS to be mounted in the container. The build.py script can be used to generate image files for specific analysis workflows, and incorporates a default build and environment setup script. You will need to provide a run script, as well as any additional configuration steps.
