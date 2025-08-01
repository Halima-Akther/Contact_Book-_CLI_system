from contact_manager import add_contact, view_contacts, search_contact, remove_contact

print("Welcome to the Contact Book CLI System!")
print("Loading contacts from contacts.json... Done!")


def main_menu():
    while True:
        print("\n=========== MENU ===========")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Remove Contact")
        print("5. Exit")
        print("============================")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            remove_contact()
        elif choice == '5':
            print("Thank you for using the Contact Book CLI System. Goodbye!")
            break
        else:
            print("Invalid input. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main_menu()
