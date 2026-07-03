import os
import shutil
import logging

# Logging Setup
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# File Categories
folders = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Documents": [".doc", ".docx", ".txt"]
}

# User Input
folder_path = input("Enter Folder Path: ")

# Check Folder
if not os.path.exists(folder_path):
    print("❌ Folder does not exist.")
    exit()

# Create Category Folders
for folder in folders:
    os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

# Organize Files
for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    extension = os.path.splitext(file)[1].lower()

    moved = False

    for folder_name, extensions in folders.items():

        if extension in extensions:

            destination = os.path.join(folder_path, folder_name, file)

            try:
                shutil.move(file_path, destination)

                print(f"✅ {file} moved to {folder_name}")

                logging.info(f"{file} moved to {folder_name}")

                moved = True

            except Exception as e:

                print(f"Error moving {file}: {e}")

                logging.error(f"Error moving {file}: {e}")

            break

    if not moved:
        print(f"⚠ No category found for {file}")
        logging.warning(f"No category found for {file}")

print("\n🎉 Files Organized Successfully!")