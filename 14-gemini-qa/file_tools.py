from pathlib import Path

def list_files(folder_path: str):
    """List the names of all files and folders inside a folder.

    Args:
        folder_path: The full path of the folder to list.
    """
    folder = Path(folder_path)

    if not folder.exists():
        return "That folder does not exist."

    all_names = []
    for each_item in folder.iterdir():
        all_names.append(each_item.name)

    return ", ".join(all_names)

def count_files(folder_path: str):
    """Count how many files are inside a folder. Subfolders are not counted.

    Args:
        folder_path: The full path of the folder to count files in.
    """
    folder = Path(folder_path)

    if not folder.exists():
        return "That folder does not exist."

    file_counter = 0

    for each_item in folder.iterdir():
        if each_item.is_file():
            file_counter += 1

    return file_counter

def read_file(file_path: str):
    """Read the text inside a file and return the beginning of it.

    Args:
        file_path: The full path of the file to read.
    """
    file = Path(file_path)
    
    if not file.exists():
        return "That file does not exist."

    file_text = file.read_text(encoding="utf-8", errors="ignore")
    return file_text[:2000]