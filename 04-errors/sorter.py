import shutil
from pathlib import Path

test_folder = Path("C:/Users/admin/OneDrive/Desktop/sorter-test")

folder_for_extension = {
    ".jpg": "Images",
    ".png": "Images",
    ".mp4": "Videos",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".zip": "Archives",
    ".exe": "Programs",
    ".jpeg": "Images",
    ".docx": "Documents",
    ".mp3": "Audio",
    ".mov": "Videos"
}

is_dry_run = True # Flip it to False only when you want to move files, so nobody moves things by accident
moved_file_count = 0

for each_file in test_folder.iterdir():
    if each_file.is_file():
        lowercase_extension = each_file.suffix.lower()
        target_folder_name = folder_for_extension.get(lowercase_extension, "Other")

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
            except PermissionError:
                print("Could not move", each_file.name, "- file is in use")
            
print(f"Moved {moved_file_count} files")