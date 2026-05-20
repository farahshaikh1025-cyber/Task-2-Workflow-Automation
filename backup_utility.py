import shutil
import os
from datetime import datetime

source_folder = "demo_files"
backup_folder = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

shutil.copytree(source_folder, backup_folder)

print("Backup completed successfully.")