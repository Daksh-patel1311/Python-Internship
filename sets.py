x={"mango","banana","apple","grapes","orange"}
print(x)
print("\n")
x.add("kiwi")
print(x)
print("\n")
x.remove("banana")
print(x)    
print("\n")

y={"pineapple","watermelon","apple","strawberry","blueberry"}
print("\n")
a=x.union(y)
print(a)
print("\n")
b=x.intersection(y)
print(b)    

print("\n")
print("Is x a subset of y?", x.issubset(y))
print("Is y a subset of x?", y.issubset(x))


list_with_duplicates = ["apple", "banana", "apple", "grapes", "banana"]
set_without_duplicates = set(list_with_duplicates)
print("\n")
print("List with duplicates:", list_with_duplicates)
print("Set without duplicates:", set_without_duplicates)