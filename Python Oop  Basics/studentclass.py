class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  # marks should be a list of integers

    def calculate_average(self):
        if not self.marks:
            return 0  # Return 0 if there are no marks
        return sum(self.marks) / len(self.marks)

    def display_details(self):
        average = self.calculate_average()
        print(f"Student Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Average Marks: {average:.2f}")

student = Student("Astha", [85, 90, 78, 92])
student.display_details()
