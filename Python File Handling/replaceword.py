def replace_word_in_file(file_path, old_word, new_word):    
try:
        with open(file_path, 'r') as file:
            contents = file.read()  
        
        updated_contents = contents.replace(old_word, new_word)  

        with open(file_path, 'w') as file:
            file.write(updated_contents)  
        
        print(f"Replaced '{old_word}' with '{new_word}' in the file: {file_path}")
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

file_path = input("Enter the file path: ")
old_word = input("Enter the word to be replaced: ") 
new_word = input("Enter the new word: ")
replace_word_in_file(file_path, old_word, new_word)
