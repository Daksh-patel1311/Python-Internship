class Car:
    def __init__(self, brand, model, speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, increment):
        self.speed += increment
        print(f"The {self.brand} {self.model} is accelerating. New speed: {self.speed} km/h")

    def brake(self, decrement):
        if self.speed - decrement < 0:
            self.speed = 0
        else:
            self.speed -= decrement
        print(f"The {self.brand} {self.model} is braking. New speed: {self.speed} km/h")

car = Car("Toyota", "Corolla")
car.accelerate(30)  
car.brake(10)
