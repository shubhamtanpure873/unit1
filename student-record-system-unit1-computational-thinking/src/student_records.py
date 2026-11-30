"""
Student Record and Academic Management System - Unit 1 (Prototype)
Computational Thinking and Basic Programming

A console, menu-driven prototype that stores student records in memory,
searches them, calculates average marks and assigns grades.
Concepts used: variables, data types, input/output formatting,
conditionals, loops and a menu-driven structure.
"""

SUBJECTS = ["Mathematics", "Science", "English"]

# Parallel lists: index i in every list describes the same student.
rolls = []
names = []
departments = []
semesters = []
marks_list = []       # each item is a list of 3 marks
attendance_list = []  # attendance percentage


def calculate_average(marks):
    """Return the average of a list of marks."""
    total = 0
    for m in marks:
        total += m
    return total / len(marks)


def calculate_grade(average):
    """Return the letter grade for an average mark (0-100)."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def read_number(prompt, low, high):
    """Keep asking until the user enters a number between low and high."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  ! Please enter a valid number.")
            continue
        if value < low or value > high:
            print(f"  ! Value must be between {low} and {high}.")
            continue
        return value


def find_index(roll):
    """Return the position of a roll number in the list, or -1."""
    for i in range(len(rolls)):
        if rolls[i] == roll:
            return i
    return -1


def add_student():
    print("\n--- Add Student ---")
    roll = input("Roll number : ").strip()
    if roll == "":
        print("  ! Roll number cannot be empty.")
        return
    if find_index(roll) != -1:
        print("  ! A student with this roll number already exists.")
        return
    name = input("Name        : ").strip()
    if name == "":
        print("  ! Name cannot be empty.")
        return
    department = input("Department  : ").strip()
    semester = int(read_number("Semester (1-8): ", 1, 8))
    marks = []
    for subject in SUBJECTS:
        marks.append(read_number(f"Marks in {subject} (0-100): ", 0, 100))
    attendance = read_number("Attendance % (0-100): ", 0, 100)

    rolls.append(roll)
    names.append(name)
    departments.append(department)
    semesters.append(semester)
    marks_list.append(marks)
    attendance_list.append(attendance)
    print(f"  Student '{name}' added successfully.")


def print_student(i):
    avg = calculate_average(marks_list[i])
    print(f"  Roll No    : {rolls[i]}")
    print(f"  Name       : {names[i]}")
    print(f"  Department : {departments[i]}")
    print(f"  Semester   : {semesters[i]}")
    for s in range(len(SUBJECTS)):
        print(f"  {SUBJECTS[s]:<11}: {marks_list[i][s]:.1f}")
    print(f"  Average    : {avg:.2f}")
    print(f"  Grade      : {calculate_grade(avg)}")
    print(f"  Attendance : {attendance_list[i]:.1f}%")


def display_students():
    print("\n--- All Student Records ---")
    if len(rolls) == 0:
        print("  No records available.")
        return
    print(f"{'Roll':<8}{'Name':<16}{'Dept':<8}{'Sem':<5}{'Avg':>7}  Grade")
    print("-" * 52)
    for i in range(len(rolls)):
        avg = calculate_average(marks_list[i])
        print(f"{rolls[i]:<8}{names[i]:<16}{departments[i]:<8}"
              f"{semesters[i]:<5}{avg:>7.2f}  {calculate_grade(avg)}")
    print(f"\nTotal students: {len(rolls)}")


def search_student():
    print("\n--- Search Student ---")
    roll = input("Enter roll number: ").strip()
    i = find_index(roll)
    if i == -1:
        print("  Student not found.")
    else:
        print_student(i)


def show_average_and_grade():
    print("\n--- Average Marks and Grade ---")
    roll = input("Enter roll number: ").strip()
    i = find_index(roll)
    if i == -1:
        print("  Student not found.")
        return
    avg = calculate_average(marks_list[i])
    print(f"  {names[i]}: average = {avg:.2f}, grade = {calculate_grade(avg)}")


def display_menu():
    print("\n==== Student Record Management System ====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student")
    print("4. Calculate average and grade")
    print("5. Exit")


def main():
    running = True
    while running:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_average_and_grade()
        elif choice == "5":
            print("Thank you for using the system. Goodbye!")
            running = False
        else:
            print("  ! Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
