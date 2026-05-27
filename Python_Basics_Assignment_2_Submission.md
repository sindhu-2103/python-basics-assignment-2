# Python Basics Assignment 2

## 1. Grade Checker

### Program

```python
score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")
```

### Explanation

In this program, I used basic if-else conditions to check the marks entered by the user. Based on the score, the program prints the correct grade. Scores 90 and above get A, 80 to 89 get B, 70 to 79 get C, 60 to 69 get D, and below 60 gets F.

Screenshot: `screenshots/01_grade_checker.png`

---

## 2. Student Grades

### Program

```python
student_grades = {
    "Sindhu": "A",
    "Ravi": "B",
    "Priya": "C"
}

while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Print all grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        student_grades[name] = grade
        print("Student added successfully.")

    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in student_grades:
            grade = input("Enter new grade: ")
            student_grades[name] = grade
            print("Grade updated successfully.")
        else:
            print("Student not found.")

    elif choice == "3":
        print("\nStudent Grades:")
        for name, grade in student_grades.items():
            print(name, ":", grade)

    elif choice == "4":
        break

    else:
        print("Invalid choice.")
```

### Explanation

In this program, I used a dictionary to store student names as keys and grades as values. The user can add a new student, update an existing student's grade, and print all student grades. I used if-else statements to perform different actions based on the user's choice.

Screenshot: `screenshots/02_student_grades.png`

---

## 3. Write to a File

### Program

```python
file = open("sample.txt", "w")
file.write("This is my second assignment.\n")
file.write("I am learning Python file handling.\n")
file.write("This content is written using the write function.\n")
file.close()

print("Content written to sample.txt successfully.")
```

### Explanation

In this program, I used the `open()` function in write mode to create a text file named `sample.txt`. Then I used the `write()` function to add content to the file. Finally, I closed the file using `close()`.

Screenshot: `screenshots/03_write_to_file.png`

---

## 4. Read from a File

### Program

```python
file = open("sample.txt", "r")
content = file.read()
file.close()

print("File Content:")
print(content)
```

### Explanation

In this program, I used the `open()` function in read mode to open `sample.txt`. I used `file.read()` to read the complete file content and printed it using `print()`.

Screenshot: `screenshots/04_read_from_file.png`

---

## Conclusion

In this assignment, I practiced Python if-else statements, dictionaries, and file handling operations such as writing to a file and reading from a file.
