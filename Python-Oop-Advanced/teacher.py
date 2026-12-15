class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

if __name__ == "__main__":
    teacher = Teacher("Mr. Smith", 40, "Mathematics")
    student = Student("Alice", 16, "10th Grade")

    print(f"Teacher: {teacher.name}, Age: {teacher.age}, Subject: {teacher.subject}")
    print(f"Student: {student.name}, Age: {student.age}, Grade: {student.grade}")   
    