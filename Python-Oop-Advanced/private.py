class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age >= 0:
            self.__age = age


if __name__ == "__main__":
    person = Person("Alice", 30)
    print(f"Name: {person.get_name()}")
    print(f"Age: {person.get_age()}")
    person.set_name("Bob")
    person.set_age(25)
    print(f"Name: {person.get_name()}")
    print(f"Age: {person.get_age()}")