try:

    with open('sky.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: The file 'sky.txt' was not found. Please check the file name and try again.")
except PermissionError:
    print("Error: Permission denied. Please check your permissions and try again.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")