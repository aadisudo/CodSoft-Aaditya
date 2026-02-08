contacts = []


def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Name: ")
    phone = input("Phone Number: ")
    email = input("Email: ")
    address = input("Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact added successfully ")


def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found ")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']}")


def search_contact():
    print("\n--- Search Contact ---")
    key = input("Enter name or phone number to search: ")

    found = False
    for contact in contacts:
        if key.lower() in contact["name"].lower() or key == contact["phone"]:
            print("\nContact Found....")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
            found = True

    if not found:
        print("Contact not found ❌")


def update_contact():
    view_contacts()
    if not contacts:
        return

    index = int(input("\nEnter contact number to update: ")) - 1

    if index < 0 or index >= len(contacts):
        print("Invalid contact number ")
        return

    print("\nLeave blank to keep existing value")

    contact = contacts[index]
    name = input(f"New Name ({contact['name']}): ") or contact["name"]
    phone = input(f"New Phone ({contact['phone']}): ") or contact["phone"]
    email = input(f"New Email ({contact['email']}): ") or contact["email"]
    address = input(f"New Address ({contact['address']}): ") or contact["address"]

    contact.update({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    print("Contact updated successfully")


def delete_contact():
    view_contacts()
    if not contacts:
        return

    index = int(input("\nEnter contact number to delete: ")) - 1

    if index < 0 or index >= len(contacts):
        print("Invalid contact number ")
        return

    contacts.pop(index)
    print("Contact deleted successfully...")


# -------- MAIN MENU --------
while True:
    print("\n====== Contact Management System ======")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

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
        print("Exiting program. Bye 👋")
        break
    else:
        print("Invalid Input!!")
