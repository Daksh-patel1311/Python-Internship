class Shop:
    def __init__(self):
        self.products = []  # Initialize an empty list to store products

    def add_product(self, product_name, price):
        product = {'name': product_name, 'price': price}
        self.products.append(product)  # Add the product to the list

    def list_products(self):
        if not self.products:
            print("No products available.")
            return
        print("Available Products:")
        for product in self.products:
            print(f"Product Name: {product['name']}, Price: ${product['price']:.2f}")

shop = Shop()
shop.add_product("Laptop", 999.99)
shop.add_product("Smartphone", 499.99)
shop.list_products()
