from pathlib import Path

def list_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        return "That folder does not exist."

    all_names = []
    for each_item in folder.iterdir():
        all_names.append(each_item.name)

    return ", ".join(all_names)

list_files_tool_description = {
    "type":"function",
    "function": {
        "name":"list_files",
        "description":"List the names of all files and folders inside a folder on this computer.",
        "parameters":{
            "type": "object",
            "properties":{
                "folder_path":{
                    "type":"string",
                    "description":"The full path of the folder to list.",
                },
            },
            "required":["folder_path"],
        },
    },
}

print(list_files_tool_description["function"]["name"])

def count_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        return "That folder does not exist."

    file_counter = 0

    for each_item in folder.iterdir():
        if each_item.is_file():
            file_counter += 1

    return file_counter

count_files_tool_description = {
    "type":"function",
    "function": {
        "name":"count_files",
        "description":"Count how many files are inside a folder on this computer. Subfolders are not counted.",
        "parameters":{
            "type": "object",
            "properties":{
                "folder_path":{
                    "type":"string",
                    "description":"The full path of the folder to count files in.",
                },
            },
            "required":["folder_path"],
        },
    },
}

print(count_files("C:/Users/admin/OneDrive/Desktop"))
print(count_files_tool_description["function"]["name"])
    