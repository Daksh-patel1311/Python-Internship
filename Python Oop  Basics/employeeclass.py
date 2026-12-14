class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: ${self.salary}")

employee = Employee("John Doe", 50000)
employee.display_details()
