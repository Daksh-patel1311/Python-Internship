my_list = [1, 2, 3, 4, 5]           
def access_element(index):  
    try:
        element = my_list[index]
        print(f"Element at index {index}: {element}")
    except IndexError:
        print(f"IndexError: The index {index} is out of range. Please provide a valid index.")

access_element(2)          
access_element(10)  

