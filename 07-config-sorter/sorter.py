import json
import shutil
from datetime import datetime
from pathlib import Path

with open("config.json","r") as config_file:
    config = json.load(config_file)

test_folder = Path(config["test_folder"])
folder_for_extension = config["folder_for_extension"]
is_dry_run = config["is_dry_run"]
default_folder = config["default_folder"]
moved_file_count = 0

log_file_path = Path("move_log.json")
if log_file_path.exists():
    with open(log_file_path, "r") as log_file:
        move_log = json.load(log_file)
else:
    move_log = []

for each_file in test_folder.iterdir():
    if each_file.is_file():
        lowercase_extension = each_file.suffix.lower()
        target_folder_name = folder_for_extension.get(lowercase_extension, default_folder)

        target_folder = test_folder / target_folder_name

        if is_dry_run:
            print(each_file.name, "-> would go to ->", target_folder_name)
        else:
            target_folder.mkdir(exist_ok = True)
            destination_path = target_folder / each_file.name
            
            number = 1
            while destination_path.exists():
                destination_path = target_folder / f"{each_file.stem} ({number}){each_file.suffix}"
                number += 1
            try:
                shutil.move(str(each_file), str(destination_path))
                moved_file_count += 1
                print("Moved", each_file.name, "->", target_folder_name)
                move_log.append({
                    "file_name" : each_file.name,
                    "moved_to" : target_folder_name,
                    "moved_at" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
            except PermissionError:
                print("Could not move", each_file.name, "- file is in use")
            
print(f"Moved {moved_file_count} files")

with open("move_log.json", "w") as log_file:
    json.dump(move_log, log_file, indent=4)