# Simple Contact Book using dictionaries, strings and lists

contacts = []   # list that holds all contacts (each contact is a dictionary)


def find_contact(name):
    """Return the contact with this name, or None if not found."""
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def add_contact():
    name = input("Enter name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    if find_contact(name):
        print("Contact already exists.")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    contacts.append({"name": name, "phone": phone, "email": email})
    print("Contact added successfully.")


def show_contact(contact):
    print(f"Name : {contact['name']}")
    print(f"Phone: {contact['phone']}")
    print(f"Email: {contact['email']}")
    print("-" * 25)


def view_contacts():
    if not contacts:
        print("Contact book is empty.")
        return
    print("\n--- All Contacts ---")
    for contact in contacts:
        show_contact(contact)


def search_contact():
    name = input("Enter name to search: ").strip()
    contact = find_contact(name)
    if contact:
        show_contact(contact)
    else:
        print("Contact not found.")


def update_contact():
    name = input("Enter name to update: ").strip()
    contact = find_contact(name)
    if not contact:
        print("Contact not found.")
        return

    phone = input("New phone (press Enter to keep old): ").strip()
    email = input("New email (press Enter to keep old): ").strip()

    if phone:
        contact["phone"] = phone
    if email:
        contact["email"] = email
    print("Contact updated.")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    contact = find_contact(name)
    if contact:
        contacts.remove(contact)
        print("Contact deleted.")
    else:
        print("Contact not found.")


def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()