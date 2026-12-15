class Parent1:
    def __init__(self):
        self.attr1 = "Attribute 1"

    def method1(self):
        return "Method 1 from Parent1"

class Parent2:
    def __init__(self):
        self.attr2 = "Attribute 2"

    def method2(self):
        return "Method 2 from Parent2"

class Child(Parent1, Parent2):
    def __init__(self):
        Parent1.__init__(self)
        Parent2.__init__(self)

    def method3(self):
        return "Method 3 from Child"

if __name__ == "__main__":
    child = Child()
    print(child.attr1)
    print(child.attr2)
    print(child.method1())
    print(child.method2())
    print(child.method3())
