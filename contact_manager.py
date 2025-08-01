from file_operations import save_contacts, load_contacts
from validation import validate_name, validate_phone, validate_email

contacts = load_contacts()


def add_contact():
    name = input("Enter Name: ")
    if not validate_name(name):
        return

    phone = input("Enter Phone Number: ")
    if not validate_phone(phone):
        return

    for contact in contacts:
        if contact['phone'] == phone:
            print("Error: Phone number already exists for another contact.")
            return

    email = input("Enter Email: ")
    if not validate_email(email):
        return

    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added successfully!")


def view_contacts():
    global contacts
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    print("\n===== All Contacts =====")
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. Name    : {contact['name']}")
        print(f"   Phone   : {contact['phone']}")
        print(f"   Email   : {contact['email']}")
        print(f"   Address : {contact['address']}")
        print("--------------------------")
    print("=========================")


def search_contact():
    global contacts
    contacts = load_contacts()
    term = input("Enter search term (name/email/phone): ").lower()
    found = False

    for contact in contacts:
        if (term in contact['name'].lower() or
            term in contact['email'].lower() or
                term in contact['phone']):
            print("\nSearch Result:")
            print(f"Name    : {contact['name']}")
            print(f"Phone   : {contact['phone']}")
            print(f"Email   : {contact['email']}")
            print(f"Address : {contact['address']}")
            print("--------------------------")
            found = True

    if not found:
        print("No matching contact found.")


def remove_contact():
    global contacts
    contacts = load_contacts()
    phone = input("Enter the phone number of the contact to delete: ")

    for contact in contacts:
        if contact['phone'] == phone:
            confirm = input(
                f"Are you sure you want to delete {phone}? (y/n): ").lower()
            if confirm == 'y':
                contacts = [c for c in contacts if c['phone'] != phone]
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled.")
            return

    print("Contact not found.")
