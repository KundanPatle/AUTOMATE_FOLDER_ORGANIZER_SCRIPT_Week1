import os
import shutil

FOLDER_PATH = input("Enter folder path to organize: ")


FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav"],
    "Video": [".mp4", ".mkv"],
    "Programs": [".py", ".java", ".c", ".cpp"]
}

for folder in FILE_TYPES:
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

for file_name in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH, file_name)

    if os.path.isfile(file_path):
        file_ext = os.path.splitext(file_name)[1].lower()

        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                destination = os.path.join(FOLDER_PATH, folder, file_name)

                
                if os.path.exists(destination):
                    base, ext = os.path.splitext(file_name)
                    count = 1
                    while os.path.exists(destination):
                        new_name = f"{base}_{count}{ext}"
                        destination = os.path.join(FOLDER_PATH, folder, new_name)
                        count += 1

                shutil.move(file_path, destination)
                break

print("\nFolder organization complete!")
