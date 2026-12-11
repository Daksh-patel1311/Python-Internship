def write_sentences_to_file(file_path): 
    try:
        with open(file_path, 'w') as file:
            for i in range(5):
                sentence = input(f"Enter sentence {i + 1}: ")
                file.write(sentence + '\n')  
        print(f"File saved successfully: {file_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

file_path = input("Enter the file path to save the sentences: ")
write_sentences_to_file(file_path)
