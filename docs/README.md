# Student Grade Management System 👩‍🏫📝
_made by Ananya Singh [BC2025009]_


## ☑️ Project Description
This project is a command-line application that allows you to:
- Add new students
- Add grades for students in different subjects
- View all students and their grades
- Search for a specific student by roll number
- View statistics about class performance

## 📍 Concepts Used
For this project I have used the following Python concepts:

1. **Data Types**
   - Strings: Student names, subjects
   - Integers: Roll numbers, menu choices
   - Floats: Marks and averages
   - Lists: Storing multiple students and grades
   - Tuples: Storing (subject, marks) pairs
   - Dictionaries: Storing student information

2. **Control Structures**
   - `if-else` statements: Menu navigation and grade calculation
   - `for` loops: Iterating through students and grades
   - `while` loop: Main program loop

3. **Functions**
   - Modular code organization
   - Function parameters and return values

4. **File Handling**
   - Reading from JSON files
   - Writing to JSON files
   - File existence checking

5. **Built-in Functions**
   - `len()`: Getting list length
   - `sum()`: Calculating totals
   - `max()` and `min()`: Finding highest and lowest scores
   - `print()` and `input()`: User interaction

## 📁 Project Structure

```
AnanyaSingh/
└── src/                  # Source folder
    └── grade_manager.py  # Python program
└── docs/                 # Document folder
    └── README.md         #This File
└── data/                 # Data folder
    └── students.json     # Student data storage 
```

## ⚙️ Features

### 1. Add Student
- Enter student name and roll number
- Student information is stored in a dictionary

### 2. Add Grade
- Select a student from the list
- Add subject name and marks
- Grades are stored as tuples in a list

### 3. Display All Students
- Shows all students with their grades
- Calculates average marks
- Assigns letter grades (A+, A, B, C, D, F)

### 4. Find Student
- Search for a student by roll number
- Display their grades if available

### 5. Statistics
- Total number of students
- Highest and lowest averages
- Overall class average

## 📊 Grading System

- **A+**: 90% and above
- **A**: 80% - 89%
- **B**: 70% - 79%
- **C**: 60% - 69%
- **D**: 50% - 59%
- **F**: Below 50%

## 📦 Data Storage

Student data is stored in `data/students.json` in JSON format. The data structure looks like:

```json
[
  {
    "name": "Ananya Singh",
    "roll_no": "009",
    "grades": [
      ["Mathematics", 85.5],
      ["Physics", 92.0],
      ["Chemistry", 78.5]
    ]
  }
]
```


---

**_THANK YOU! 🚀_**

