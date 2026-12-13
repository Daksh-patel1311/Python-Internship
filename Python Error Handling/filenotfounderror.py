try:        
    # Attempt to open a file that may not exist
    with open('sky.txt', 'r') as file:
        content = file.read()
        print(content)  
except FileNotFoundError:
    print("Error: The file 'sky.txt' was not found. Please check the file name and try again.")     