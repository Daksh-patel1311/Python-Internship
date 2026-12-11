def count_words(file_path):     
    try:
        with open(file_path, 'r') as file:
            contents = file.read()  
            words = contents.split()  
            word_count = {}  

            for word in words:
                word = word.lower()  
                if word in word_count:
                    word_count[word] += 1
                else:
                    word_count[word] = 1

        print("Word count:")
        for word, count in word_count.items():
            print(f"{word}: {count}")

    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:  
        print(f"An error occurred: {e}")

file_path = input("Enter the file path: ")  
count_words(file_path)