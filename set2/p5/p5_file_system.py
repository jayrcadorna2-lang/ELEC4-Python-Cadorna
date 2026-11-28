# Name: Jay-R Cadorna
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: November 28, 2026

import csv
import os

FILE_NAME = "students.txt"
students = []

def load_records():
    records = []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) == 4:
                    records.append({"id": row[0], "name": row[1], "section": row[2], "average": row[3]})
    except FileNotFoundError:
        print("No existing file found. Starting with an empty record list.")
    return records

def save_records():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for student in students:
            writer.writerow([student["id"], student["name"], student["section"], student["average"]])

def add_student():
    student_id = input("Student ID: ").strip()
    if any(s["id"] == student_id for s in students):
        print("That ID already exists.")
        return
    name = input("Full name: ").strip()
    section = input("Course/Section: ").strip()
    try:
        average = float(input("General average (0-100): "))
        if not 0 <= average <= 100:
            print("Average must be from 0 to 100.")
            return
    except ValueError:
        print("Invalid average. Please enter a number.")
        return
    students.append({"id": student_id, "name": name, "section": section, "average": f"{average:.2f}"})
    save_records()
    print("Student record saved.")

def display_students():
    if not students:
        print("No student records yet.")
        return
    print("\n--- STUDENT RECORDS ---")
    for s in students:
        print(f'ID: {s["id"]} | Name: {s["name"]} | Section: {s["section"]} | Average: {s["average"]}')

def search_student():
    student_id = input("Enter student ID to search: ").strip()
    found = next((s for s in students if s["id"] == student_id), None)
    if found:
        print(f'Found: {found["id"]} | {found["name"]} | {found["section"]} | Average: {found["average"]}')
    else:
        print("Student ID not found.")

def update_student():
    student_id = input("Enter student ID to update: ").strip()
    found = next((s for s in students if s["id"] == student_id), None)
    if not found:
        print("Student ID not found.")
        return
    print("Leave a field blank to keep its current value.")
    name = input(f'New name [{found["name"]}]: ').strip()
    section = input(f'New course/section [{found["section"]}]: ').strip()
    average_text = input(f'New average [{found["average"]}]: ').strip()
    if name:
        found["name"] = name
    if section:
        found["section"] = section
    if average_text:
        try:
            average = float(average_text)
            if not 0 <= average <= 100:
                print("Average must be from 0 to 100. Update cancelled.")
                return
            found["average"] = f"{average:.2f}"
        except ValueError:
            print("Invalid average. Update cancelled.")
            return
    save_records()
    print("Record updated and saved.")

def main():
    global students
    students = load_records()
    while True:
        print("\n=== STUDENT INFORMATION FILE SYSTEM ===")
        print("1. Add student\n2. Display all\n3. Search by ID\n4. Update student\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1-5.")

if __name__ == "__main__":
    main()
