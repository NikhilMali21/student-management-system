def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")

    with open("data/students.txt", "a") as file:
        file.write(f"{name},{age}\n")

    print("Student added successfully!")


def view_students():
    with open("data/students.txt", "r") as file:
        students = file.readlines()

    print("\nStudent Records:")

    for student in students:
        name, age = student.strip().split(",")
        print(f"Name: {name}, Age: {age}")


def main():
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
