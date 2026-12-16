FILENAME = "document.txt"


def read_file():
    try:
        with open(FILENAME, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {FILENAME} not found.")
        return None


def show_statistics():
    text = read_file()
    if text is None:
        return
    lines = len(text.splitlines())
    words = len(text.split())
    chars = len(text)

    print("=" * 20 + " DOCUMENT REPORT " + "=" * 20)
    print(f"Target File     : {FILENAME}")
    print(f"Total Lines     : {lines}")
    print(f"Total Words     : {words}")
    print(f"Total Characters: {chars}")
    print("=" * 57)


def show_content():
    text = read_file()
    if text is None:
        return
    print(f"--- Document Preview ({FILENAME}) ---")
    for i, line in enumerate(text.splitlines(), start=1):
        print(f"{i:3} | {line}")


def main():
    print("=" * 45)
    print("       DOCUMENT STATISTICS ANALYZER")
    print("=" * 45)

    while True:
        print("\nSelect an operation:")
        print("1. Calculate Document Statistics")
        print("2. Display Document Content")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            show_statistics()
        elif choice == "2":
            show_content()
        elif choice == "3":
            print("Thank you for using Document Statistics Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()