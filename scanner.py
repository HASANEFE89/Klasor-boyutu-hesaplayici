import os


def get_folder_size(path):
    total_size = 0

    for folder, subfolders, files in os.walk(path):
        for file in files:
            file_path = os.path.join(folder, file)
            try:
                total_size += os.path.getsize(file_path)
            except PermissionError:
                pass  # Skip files we can't access


    return total_size



def count_files(path):
    total_files = 0

    for folder, subfolders, files in os.walk(path):
        total_files += len(files)

    return total_files