def print_lines_with_word(file_path, specific_word):    
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()  
            found_lines = [line for line in lines if specific_word in line]  

        if found_lines:
            print(f"Lines containing the word '{specific_word}':")
            for line in found_lines:
                print(line.strip())  
        else:
            print(f"No lines found containing the word '{specific_word}'.")

    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:  
        print(f"An error occurred: {e}")
file_path = input("Enter the file path: ")
specific_word = input("Enter the specific word to search for: ")
print_lines_with_word(file_path, specific_word)

