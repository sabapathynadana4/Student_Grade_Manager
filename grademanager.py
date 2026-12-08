
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


def add_student(students):
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    mark_input = input("Enter mark (0-100): ").strip()

    if not mark_input:
        print("Mark cannot be empty.")
        return

    try:
        mark = float(mark_input)

        if mark < 0 or mark > 100:
            print("Invalid mark! Enter a value between 0 and 100.")
            return

    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    student = {
        "name": name,
        "mark": mark,
        "grade": get_grade(mark)
    }

    students.append(student)

    print(f"Student {name} added successfully!")


def show_results(students):
    if not students:
        print("No student records available.")
        return

    print("\n{:<20} {:<10} {:<10}".format(
        "Name", "Mark", "Grade"
    ))
    print("-" * 40)

    for student in students:
        print("{:<20} {:<10.2f} {:<10}".format(
            student["name"],
            student["mark"],
            student["grade"]
        ))

    marks = [student["mark"] for student in students]

    print("-" * 40)
    print(f"Class Average: {sum(marks) / len(marks):.2f}")
    print(f"Highest Mark: {max(marks):.2f}")
    print(f"Lowest Mark: {min(marks):.2f}")


# Main program execution
students = []

# Add three students
add_student(students)
add_student(students)
add_student(students)

# Display all student results
show_results(students)
