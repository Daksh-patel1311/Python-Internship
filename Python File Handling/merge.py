def merge_files(file1_path, file2_path, merged_file_path):
    try:
        with open(file1_path, 'r') as file1:
            content1 = file1.read()
        
        with open(file2_path, 'r') as file2:
            content2 = file2.read()

        with open(merged_file_path, 'w') as merged_file:
            merged_file.write(content1 + content2)

        print(f"Files merged successfully into {merged_file_path}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

file1 = input("Enter the path of the first file: ")
file2 = input("Enter the path of the second file: ")
merged_file = input("Enter the path of the merged file: ")

merge_files(file1, file2, merged_file)
