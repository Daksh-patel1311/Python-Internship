Create a Book class to store title, author, and price, and display details.
```class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_details(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: ${self.price:.2f}")


book = Book("The Great Gatsby", "F. Scott Fitzgerald", 10.99)   
book.display_details()

