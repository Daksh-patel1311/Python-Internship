def count_lines(file_path):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()  
            line_count = len(lines)
        print(f"The number of lines in the file is: {line_count}")
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:  
        print(f"An error occurred: {e}")        

file_path = input("Enter the file path: ")  
count_lines(file_path)