# Simple Student Tracker in Python

def show_menu():
    print("\n--- Student Tracker ---")
    print("1. View students")
    print("2. Add student")
    print("3. Remove student")
    print("4. Exit")

def view_students(students):
    if not students:
        print("No students yet!")
    else:
        print("\nList of students:")
        for i, student in enumerate(students, 1):
            print(f"{i}. {student}")

def add_student(students):
    name = input("Enter student name: ")
    students.append(name)
    print(f"Student '{name}' added!")

def remove_student(students):
    view_students(students)
    try:
        num = int(input("Enter student number to remove: "))
        removed = students.pop(num - 1)
        print(f"Student '{removed}' removed!")
    except (ValueError, IndexError):
        print("Invalid student number.")

def main():
    students = []
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            view_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            remove_student(students)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
