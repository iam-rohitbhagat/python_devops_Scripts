import os

def files_in_folder_path(folder):
    try:
        files = os.listdir(folder)
        return files, None
    except FileNotFoundError:
        return None, "Folder not found"
    except PermissionError:
        return None, "Permission denied"

def main():
    folder_path = input("enter the file path with space:").split()

    for folder in folder_path:
        files, error_message = files_in_folder_path(folder)

        if files:
            for file in files:
                print(file)
        else:
            print("not found")

if __name__ == "__main__":
    main()
