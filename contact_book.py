# Contact Book

contacts = {}

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        contacts[name] = {"Phone": phone, "Email": email}
        print("Contact added successfully!")

    elif choice == "2":
        if contacts:
            print("\nContact List:")
            for name, details in contacts.items():
                print("---------------------------")
                print("Name :", name)
                print("Phone:", details["Phone"])
                print("Email:", details["Email"])
        else:
            print("No contacts found.")

    elif choice == "3":
        name = input("Enter Name to Search: ")
        if name in contacts:
            print("\nContact Found")
            print("Name :", name)
            print("Phone:", contacts[name]["Phone"])
            print("Email:", contacts[name]["Email"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter Name to Update: ")
        if name in contacts:
            phone = input("Enter New Phone Number: ")
            email = input("Enter New Email: ")
            contacts[name] = {"Phone": phone, "Email": email}
            print("Contact updated successfully!")
        else:
            print("Contact not found.")

    elif choice == "5":
        name = input("Enter Name to Delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 6.")
