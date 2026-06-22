from database import initialize_db
import library

def print_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. List Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Add Member")
    print("6. List Members")
    print("7. Delete Member")
    print("8. Borrow Book")
    print("9. Return Book")
    print("10. List Borrowings")
    print("0. Exit")
    print("======================================")

def main():
    initialize_db()
    while True:
        print_menu()
        choice = input("Choice: ").strip()

        if choice == "1":
            title = input("Book title: ")
            author = input("Author: ")
            year = input("Year: ")
            library.add_book(title, author, int(year))
            print("Book added.")

        elif choice == "2":
            books = library.list_books()
            if not books:
                print("No books yet.")
            for b in books:
                status = "Available" if b[4] == 1 else "Borrowed"
                print(f"[{b[0]}] {b[1]} - {b[2]} ({b[3]}) | {status}")

        elif choice == "3":
            book_id = int(input("Book ID to update: "))
            title = input("New title: ")
            author = input("New author: ")
            year = int(input("New year: "))
            library.update_book(book_id, title, author, year)
            print("Book updated.")

        elif choice == "4":
            book_id = int(input("Book ID to delete: "))
            library.delete_book(book_id)
            print("Book deleted.")

        elif choice == "5":
            name = input("Member name: ")
            email = input("Email: ")
            library.add_member(name, email)
            print("Member added.")

        elif choice == "6":
            members = library.list_members()
            if not members:
                print("No members yet.")
            for m in members:
                print(f"[{m[0]}] {m[1]} - {m[2]}")

        elif choice == "7":
            member_id = int(input("Member ID to delete: "))
            library.delete_member(member_id)
            print("Member deleted.")

        elif choice == "8":
            book_id = int(input("Book ID to borrow: "))
            member_id = int(input("Member ID: "))
            success = library.borrow_book(book_id, member_id)
            if success:
                print("Book borrowed successfully.")
            else:
                print("Book not available or not found.")

        elif choice == "9":
            book_id = int(input("Book ID to return: "))
            library.return_book(book_id)
            print("Book returned.")

        elif choice == "10":
            borrowings = library.list_borrowings()
            if not borrowings:
                print("No borrowing records yet.")
            for row in borrowings:
                return_date = row[4] if row[4] else "Not returned yet"
                print(f"[{row[0]}] {row[1]} -> {row[2]} | Borrowed: {row[3]} | Returned: {return_date}")

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()