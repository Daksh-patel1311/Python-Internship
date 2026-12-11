def read_file(file_path):   
    try:
        with open(file_path, 'r') as file:
            contents = file.read()  
        print(contents)
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:  
        print(f"An error occurred: {e}")


file_path = input("Enter the file path: ")  # Replace with your file path
read_file(file_path)    

