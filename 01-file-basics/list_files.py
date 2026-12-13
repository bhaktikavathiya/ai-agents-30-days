import os

folder_path = "C:/Users/admin/Downloads"
all_names_in_folder = os.listdir(folder_path)

for each_name in all_names_in_folder:
    print(each_name)
