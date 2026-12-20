import os   

def list_files(directory):
    return os.listdir(directory)

directory = input("Enter the directory path to list files: ")
print(list_files('.'))  # Lists files in the current directory  

