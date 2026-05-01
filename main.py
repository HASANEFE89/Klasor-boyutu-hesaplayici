import os
from scanner import get_folder_size, count_files



path = input("Enter folder path: ")


if not os.path.exists(path):

    print("Error: The path does not exist.")

elif not os.path.isdir(path):

    print("Error: The path is not a folder.")
    
else:
    
    size_in_bytes = get_folder_size(path)
    total_files = count_files(path)

    
    size_in_kb = size_in_bytes / 1024
    size_in_mb = size_in_bytes / (1024 * 1024)

    
    print(f"\nTotal size: {size_in_bytes} bytes ({size_in_kb:.2f} KB / {size_in_mb:.2f} MB)")

    print(f"Total files: {total_files}")