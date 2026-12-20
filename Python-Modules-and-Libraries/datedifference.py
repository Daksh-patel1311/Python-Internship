Write a program to calculate the difference between two dates.
```python
from datetime import datetime

# Function to calculate the difference between two dates
def date_difference(date1, date2):
    return abs((date2 - date1).days)    

# Input dates in YYYY-MM-DD format
date_str1 = input("Enter the first date (YYYY-MM-DD): ")    
date_str2 = input("Enter the second date (YYYY-MM-DD): ")

# Convert the date strings to datetime objects
date1 = datetime.strptime(date_str1, "%Y-%m-%d")
date2 = datetime.strptime(date_str2, "%Y-%m-%d")

# Calculate the difference
diff = date_difference(date1, date2)
print(f"The difference between the two dates is {diff} days.")
    