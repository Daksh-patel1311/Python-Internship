class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors

    def start_engine(self):
        return f"{self.brand} {self.model} car engine started."

class ElectricCar(Car):
    def __init__(self, brand, model, doors, battery_capacity):
        super().__init__(brand, model, doors)
        self.battery_capacity = battery_capacity

    def start_engine(self):
        return f"{self.brand} {self.model} electric car engine started with {self.battery_capacity} kWh battery."

if __name__ == "__main__":
    car = Car("Toyota", "Camry", 4)
    electric_car = ElectricCar("Tesla", "Model S", 4, 100)

    print(car.start_engine())  
    print(electric_car.start_engine())  

    