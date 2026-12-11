# prepare_dataset_split.py
- Dynamically discovers every subdirectory inside aasha/data/raw (ignoring hidden folders like .git or .DS_Store), 
- The folder name is the class label, and the images inside are the samples for that class.
- Handles new folders and new images automatically, so you don't have to manually update the manifest.
- Outputs dataset_split.csv with required split.