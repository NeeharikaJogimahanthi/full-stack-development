students = []
def add_student(name, marks):
    students.append({"name":name,"marks":marks})
    print("Student added successfully")
def average_marks():
    total=0
    for student in students:
        total += student["marks"]
    average = total / len(students)
    print(f"Average Marks:{average}") 
def highest_marks():
    Topper = max(student["marks"] for student in students)
    print(f"Topper's Marks: {Topper}")
def grade_distribution():
    grades={"A":0,"B":0,"C":0,"D":0,"F":0}
    for student in students:
        marks = student["marks"]
        if marks > 85:
            grades["A"]+=1
        elif marks > 70:
            grades["B"]+=1  
        elif marks > 55:
            grades["C"]+=1
        elif marks > 40:
            grades["D"]+=1
        else:
            grades["F"]+=1
    print("Grade Distribution:")
    for grade, count in grades.items():
        print(f"{grade}: {count}")
def display_students():
    print("Student Details:")
    for student in students:
        print(f"Name: {student['name']}, Marks: {student['marks']}")
while True:
    print("\nMenu:")
    print("1. Add Student")
    print("2. Average Marks")
    print("3. Highest Marks")
    print("4. Grade Distribution")
    print("5. Display Students")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        name = input("Enter student name: ")
        marks = float(input("Enter student marks: "))
        add_student(name, marks)
    elif choice == '2':
        average_marks()
    elif choice == '3':
        highest_marks()
    elif choice == '4':
        grade_distribution()
    elif choice == '5':
        display_students()
    elif choice == '6':
        break
    else:
        print("Invalid choice! Please try again.")
