FILENAME = "marks.txt"


def read_records():
    records = []
    try:
        with open(FILENAME, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    name, marks = line.rsplit(",", 1)
                    records.append((name, int(marks)))
    except FileNotFoundError:
        pass  # no file yet means no records
    return records


def display_records():
    records = read_records()
    if not records:
        print("No records found.")
        return

    print("-" * 20 + " STUDENT MARKS LEDGER " + "-" * 20)
    print(f"{'No.':<6}{'Student Name':<24}Marks Obtained")
    print("-" * 52)
    for i, (name, marks) in enumerate(records, start=1):
        print(f"{i:<6}{name:<24}{marks}")

    total = sum(m for _, m in records)
    average = total / len(records)
    print("=" * 52)
    print(f"Total Students : {len(records)}")
    print(f"Total Marks    : {total}")
    print(f"Class Average  : {average:.2f}")
    print("=" * 52)


def add_record():
    name = input("Enter Student Name: ").strip()
    if not name or "," in name:
        print("[ERROR] Invalid name.")
        return
    try:
        marks = int(input("Enter Marks (0-100): "))
    except ValueError:
        print("[ERROR] Marks must be a number.")
        return
    if not 0 <= marks <= 100:
        print("[ERROR] Marks must be between 0 and 100.")
        return

    with open(FILENAME, "a") as f:
        f.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def main():
    print("=" * 45)
    print("     STUDENT MARKS FILE HANDLING TOOL")
    print("=" * 45)

    while True:
        print("\nSelect an operation:")
        print("1. Display Records & Class Average")
        print("2. Add & Store Student Marks")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            display_records()
        elif choice == "2":
            add_record()
        elif choice == "3":
            print("Thank you for using Student Marks Tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()