# Name: Jay-R Cadorna
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 28, 2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old.")

class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(f"Student: {self.name} | Age: {self.age} | ID: {self.student_id} | Course: {self.course}")

class Teacher(Person):
    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    def introduce(self):
        print(f"Teacher: {self.name} | Age: {self.age} | Subject: {self.subject} | Department: {self.department}")

def main():
    people = [
        Person("Alex", 20),
        Student("Jay-R", 21, "2026001", "BSIT"),
        Teacher("Mr. Ferrer", 35, "Python Programming", "IT Department")
    ]
    print("=== INTRODUCTIONS (POLYMORPHISM) ===")
    for person in people:
        person.introduce()

if __name__ == "__main__":
    main()

# Inheritance allows Student and Teacher to reuse the common name and age attributes from Person.
# Both child classes call super().__init__() to initialize their parent class.
# They override introduce() to provide their own version of the method.
# Polymorphism is demonstrated when the same introduce() call works differently for each object in the people list.
