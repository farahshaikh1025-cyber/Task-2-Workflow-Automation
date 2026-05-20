import os
import shutil
import argparse
import logging

logging.basicConfig(level=logging.INFO)

def organize_files(folder):
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        if os.path.isfile(file_path):
            extension = filename.split('.')[-1]

            target_folder = os.path.join(folder, extension.upper())

            os.makedirs(target_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(target_folder, filename))

            logging.info(f"Moved {filename} to {target_folder}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", help="Folder path")

    args = parser.parse_args()

    organize_files(args.folder)