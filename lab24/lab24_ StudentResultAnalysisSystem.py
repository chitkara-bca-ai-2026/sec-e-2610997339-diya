import csv

FILENAME = "students.csv"


def read_students():
    try:
        with open(FILENAME, "r", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: {FILENAME} not found.")
        return None


def print_table(title, students):
    print("=" * 15 + f" {title} " + "=" * 15)
    print(f"{'Roll No':<10}{'Name':<16}{'Subject':<12}Marks")
    print("-" * 50)
    for s in students:
        print(f"{s['RollNo']:<10}{s['Name']:<16}{s['Subject']:<12}{s['Marks']}")
    print("=" * 50)


def display_all():
    students = read_students()
    if students is None:
        return
    print_table("ALL ENROLLED STUDENTS", students)
    print(f"Total Records: {len(students)}")


def filter_students():
    students = read_students()
    if students is None:
        return
    passed = [s for s in students if int(s["Marks"]) > 50]
    print_table("STUDENTS WITH MARKS > 50", passed)
    print(f"Qualified Students Count: {len(passed)}")


def main():
    print("=" * 45)
    print("     STUDENT RESULT ANALYSIS SYSTEM")
    print("=" * 45)

    while True:
        print("\nSelect an operation:")
        print("1. Display All Students from CSV")
        print("2. Filter Students (Marks > 50)")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            display_all()
        elif choice == "2":
            filter_students()
        elif choice == "3":
            print("Thank you for using Student Result Analysis System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()