import csv

def read_csv_file(file_path):
    try:
        with open(file_path, 'r') as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                print(', '.join(row))
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

file_path = input("Enter the path of the CSV file: ")
read_csv_file(file_path)
