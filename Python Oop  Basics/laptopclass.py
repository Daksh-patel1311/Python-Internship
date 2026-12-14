class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount):
        self.price -= self.price * discount

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Price: ${self.price:.2f}")

laptop = Laptop("Dell", "XPS 13", 1000)
laptop.display_details()
laptop.apply_discount(0.1)
laptop.display_details()
