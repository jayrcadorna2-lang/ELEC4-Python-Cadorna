# Name: Jay-R Cadorna
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: November 28, 2026

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade

    def display(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.get_grade():.2f}")

    def get_grade(self):
        return self.__grade

    def update_info(self, name=None, grade=None):
        if name:
            self.name = name
        if grade is not None:
            if not 0 <= grade <= 100:
                print("Rejected: grade must be between 0 and 100.")
                return False
            self.__grade = grade
        return True

class Subject:
    def __init__(self, subject_name, teacher):
        self.subject_name = subject_name
        self.teacher = teacher

    def display(self):
        print(f"Subject: {self.subject_name} | Teacher: {self.teacher}")

class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection: {self.section_name}")
        for student in self.students:
            student.display()

def main():
    section = Section("IV-BSIT A")
    section.add_student(Student("2026001", "Juan Dela Cruz", 89.5))
    section.add_student(Student("2026002", "Maria Santos", 92))
    section.add_student(Student("2026003", "Pedro Reyes", 85.75))

    subject = Subject("Python Programming", "Mr. Ferrer")
    subject.display()

    print("\nUpdating Juan's record...")
    section.students[0].update_info(name="Juan Dela Cruz Jr.", grade=91.0)
    print("Trying invalid grade update...")
    section.students[1].update_info(grade=120)
    section.list_students()

if __name__ == "__main__":
    main()
