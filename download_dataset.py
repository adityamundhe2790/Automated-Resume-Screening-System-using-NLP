import kagglehub
import shutil
import os

# Download dataset
path = kagglehub.dataset_download("snehaanbhawal/resume-dataset")

print("Dataset downloaded to:", path)

# Destination folder
destination = "resumes"

# Copy files into resumes folder
if not os.path.exists(destination):
    os.makedirs(destination)

for file_name in os.listdir(path):
    source_file = os.path.join(path, file_name)
    destination_file = os.path.join(destination, file_name)

    if os.path.isfile(source_file):
        shutil.copy(source_file, destination_file)

print("All resume files copied to resumes folder.")