def backup_file(original_file, backup_file):
    try:
        with open(original_file, 'r') as src:
            with open(backup_file, 'w') as dst:
                dst.write(src.read())
        print(f"File backed up successfully to {backup_file}")
    except FileNotFoundError:
        print(f"The file at {original_file} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

original = input("Enter the path of the original file: ")
backup = input("Enter the path of the backup file: ")

backup_file(original, backup)
