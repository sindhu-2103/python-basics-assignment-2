# Student Grades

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
