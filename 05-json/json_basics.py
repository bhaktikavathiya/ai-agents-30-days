import json

one_moved_file = {
    "file_name" : "notes.txt",
    "moved_to" : "Documents",
    "was_successful" : True,
}

with open("test_log.json","w") as log_file:
    json.dump(one_moved_file, log_file, indent=4)

with open("test_log.json", "r") as log_file:
    loaded_data = json.load(log_file)

print(loaded_data["moved_to"])
