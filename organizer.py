import os
import shutil

# Folder to organize
source_folder = input("Enter the folder path to organize: ")

# File type categories
file_types = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov"],
    "Code": [".py", ".cpp", ".java"]
}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
        moved = False
        for folder, extensions in file_types.items():
            if filename.lower().endswith(tuple(extensions)):
                destination = os.path.join(source_folder, folder)
                os.makedirs(destination, exist_ok=True)
                shutil.move(file_path, destination)
                moved = True
                break

        if not moved:
            other_folder = os.path.join(source_folder, "Other")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, other_folder)

print("Organization complete.")
