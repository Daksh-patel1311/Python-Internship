def append_list_to_file(file_path, string_list):    
    try:
        with open(file_path, 'a') as file:  
            for string in string_list:
                file.write(string + '\n')  
        print(f"Successfully appended {len(string_list)} strings to {file_path}.")
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

file_path = input("Enter the file path to append the strings: ")    
string_list = []
num_strings = int(input("Enter the number of strings you want to append: "))
for i in range(num_strings):
    string = input(f"Enter string {i + 1}: ")
    string_list.append(string)
append_list_to_file(file_path, string_list)