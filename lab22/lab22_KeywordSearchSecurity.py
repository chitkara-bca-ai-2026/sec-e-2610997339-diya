FILENAME = "report.txt"


def read_lines():
    try:
        with open(FILENAME, "r") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        print(f"Error: {FILENAME} not found.")
        return None


def search_keyword():
    lines = read_lines()
    if lines is None:
        return
    keyword = input("Enter keyword to search: ").strip()
    if not keyword:
        print("Keyword cannot be empty.")
        return

    print(f"--- Search Results for '{keyword}' ---")
    total = 0
    for i, line in enumerate(lines, start=1):
        count = line.lower().count(keyword.lower())
        if count > 0:
            total += count
            print(f"Line {i:2} ({count} match): {line}")

    if total:
        print(f"\n[FOUND] Total occurrences of '{keyword}': {total}")
    else:
        print(f"\n[NOT FOUND] '{keyword}' does not appear in the document.")


def view_document():
    lines = read_lines()
    if lines is None:
        return
    print(f"--- Full Report Document ({FILENAME}) ---")
    for i, line in enumerate(lines, start=1):
        print(f"{i:2} | {line}")


def main():
    print("=" * 45)
    print("         KEYWORD SEARCH UTILITY")
    print("=" * 45)

    while True:
        print("\nSelect an operation:")
        print("1. Search Keyword in Document")
        print("2. View Full Document")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            search_keyword()
        elif choice == "2":
            view_document()
        elif choice == "3":
            print("Thank you for using Keyword Search Utility. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()