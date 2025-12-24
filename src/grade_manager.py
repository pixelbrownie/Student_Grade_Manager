import os
import json

def load_students():
    data_file = "data/students.json"
    if os.path.exists(data_file):
        with open(data_file, 'r') as f:
            return json.load(f)
    return []

def save_students(students):                 #function to save student names
    data_file = "data/students.json"
    with open(data_file, 'w') as f:
        json.dump(students, f, indent=2)     #writing with a 2-space indentation for clarity

def add_student(students):                   #function to add a student
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
   
    student = {                               
        "name": name,                         
        "roll_no": roll_no,                   # Using dictionary to store student info
        "grades": []                          # List to store grades
    }
    students.append(student)
    save_students(students)
    print(f"Student {name} added successfully!")

def add_grade(students):
    if not students:
        print("No students found. Please add a student first.")
        return   
    print("\nAvailable students:")
    for i, student in enumerate(students, 1):
        print(f"{i}. {student['name']} (Roll: {student['roll_no']})")
    try:
        choice = int(input("\nSelect student number: ")) - 1
        if 0 <= choice < len(students):
            subject = input("Enter subject name: ")
            marks = float(input("Enter marks (out of 100): "))
            grade = (subject, marks)
            students[choice]['grades'].append(grade)
            save_students(students)
            print(f"Grade added for {students[choice]['name']}!")
        else:
            print("Invalid choice!")
    except ValueError:
        print("Invalid input! Please enter a number.")

def display_students(students):
    if not students:
        print("No students found.")
        return
        
    print("\n" + "="*60)
    print("STUDENT GRADE REPORT")
    print("="*60)
    
    for student in students:
        print(f"\nName: {student['name']}\n Roll Number: {student['roll_no']}")
        
        if student['grades']:
            print("Grades:")
            total_marks = 0
           
            for subject, marks in student['grades']:
                print(f"  {subject}: {marks}/100")
                total_marks += marks
            
            avg = total_marks / len(student['grades'])           # Calculating average
            print(f"Average: {avg:.2f}%")
            
            if avg >= 90:                                        #grades based on average
                grade_letter = "A+"
            elif avg >= 80:
                grade_letter = "A"
            elif avg >= 70:
                grade_letter = "B"
            elif avg >= 60:
                grade_letter = "C"
            elif avg >= 50:
                grade_letter = "D"
            else:
                grade_letter = "F"
            
            print(f"Overall Grade: {grade_letter}")
        else:
            print("No grades available yet.")
        
        print("-" * 60)


def find_student(students):
    roll_no = input("Enter the roll number you're looking for: ")
    
    found = False
    for student in students:
        if student['roll_no'] == roll_no:
            found = True
            print(f"\nStudent Found!")
            print(f"Name: {student['name']}")
            print(f"Roll Number: {student['roll_no']}")
            if student['grades']:
                print("Grades:")
                for subject, marks in student['grades']:
                    print(f"  {subject}: {marks}/100")
            else:
                print("No grades available.")
            break
    if not found:
        print("Student not found!")

def get_statistics(students):
    if not students:
        print("No students found.")
        return
    total_students = len(students)
    students_with_grades = 0
    all_averages = []
    for student in students:
        if student['grades']:
            students_with_grades += 1
            total = sum(marks for _, marks in student['grades'])
            avg = total / len(student['grades'])
            all_averages.append(avg)
    
    print("\n" + "="*60)
    print("STATISTICS")
    print("="*60)
    print(f"Total Students: {total_students}")
    print(f"Students with Grades: {students_with_grades}")
    
    if all_averages:
        #built-in functions
        print(f"Highest Average: {max(all_averages):.2f}%")
        print(f"Lowest Average: {min(all_averages):.2f}%")
        overall_avg = sum(all_averages) / len(all_averages)
        print(f"Overall Class Average: {overall_avg:.2f}%")
    print("="*60)

def main():
    if not os.path.exists("data"):              # to make a data folder if it doesn't exist
        os.makedirs("data")
    
    students = load_students()                  # to load existing students from file
    
    print("="*60)
    print("STUDENT GRADE MANAGEMENT SYSTEM")
    print("="*60)
    
    while True:
        print("\nMenu: \n1. Add Student \n2. Add Grade \n3. Display All Students \n4. Find Student by Roll Number \n5. View Statistics \n6. Exit")
        
        choice = input("\nEnter a choice (1-6): ")
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            add_grade(students)
        elif choice == '3':
            display_students(students)
        elif choice == '4':
            find_student(students)
        elif choice == '5':
            get_statistics(students)
        elif choice == '6':
            print("Thank you for using the Grading System. Goodbye!")
            break
        else:
            print("View the menu and Try again later.")


if __name__ == "__main__":
    main()