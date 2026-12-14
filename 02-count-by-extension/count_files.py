import os

folder_path = "C:/Users/admin/Downloads"
count_per_extension = {}

for each_name in os.listdir(folder_path):
    extension = os.path.splitext(each_name)[1]

    if extension in count_per_extension:
        count_per_extension[extension] = count_per_extension[extension] + 1
    else:
        count_per_extension[extension] = 1

for each_extension, how_many_files in count_per_extension.items():
    print(each_extension,":",how_many_files)