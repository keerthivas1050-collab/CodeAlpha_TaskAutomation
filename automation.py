import os
import shutil

source = "photos"
destination = "jpg_files"

os.makedirs(destination, exist_ok=True)

for file in os.listdir(source):
    if file.lower().endswith((".jpg", ".jpeg")):
        shutil.move(os.path.join(source, file), os.path.join(destination, file))
        print("Moved:", file)

print("Done!")