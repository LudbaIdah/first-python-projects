contact_book = {}

def display_menu():
    print("Contact Book Menu:")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. List All Contacts")
    print("6. Exit")

def add_contact(contact_book):
    print("")
    name = input("Input the name you want to add: ")
    phone = input("Input the phone number: ")
    email = input("Input the email: ")
    address = input("Input the address: ")
    
    if name in contact_book:
        print("Contact already exists!")
    else:
        contact_book[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }
        print("Contact added successfully!")

    print("")

def view_contact(contact_book):
    print("")
    name = input("Input the name you want to see: ")

    if name in contact_book:
        print("Name:", name)
        print("Phone:", contact_book[name]["phone"])
        print("Email:", contact_book[name]["email"])
        print("Address:", contact_book[name]["address"])
    else:
        print("Contact not found!")

    print("")

def edit_contact(contact_book):
    print("")
    edit_user = input("Input the name of the user you want to edit the information of: ")

    if edit_user in contact_book:
        new_phone = input("Enter new phone number: ")
        new_email = input("Enter new email: ")
        new_address = input("Enter new address: ")

        if new_phone == '':
            new_phone = contact_book[edit_user]['phone']
        if new_email == '':
            new_email = contact_book[edit_user]['email']
        if new_address == '':
            new_address = contact_book[edit_user]['address']
        
        contact_book[edit_user]['phone'] = new_phone
        contact_book[edit_user]['email'] = new_email
        contact_book[edit_user]['address'] = new_address

        print("Contact updated successfully!")
    else:
        print("Contact not found!")

    print("")

def delete_contact(contact_book):
    print("")
    edit_user = input("Input the name of the user whom you want to delete: ")

    if edit_user in contact_book:
        del contact_book[edit_user]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")

    print("")

def list_all_contacts(contact_book):
    print("")
    if len(contact_book) == 0:
        print("No contacts available.")
    else:
        for name in contact_book:
            print("Name:", name)
            print("Phone:", contact_book[name]["phone"])
            print("Email:", contact_book[name]["email"])
            print("Address:", contact_book[name]["address"])
            print("")

    print("")

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact(contact_book)
    elif choice == "2":
        view_contact(contact_book)
    elif choice == "3":
        edit_contact(contact_book)
    elif choice == "4":
        delete_contact(contact_book)
    elif choice == "5":
        list_all_contacts(contact_book)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")