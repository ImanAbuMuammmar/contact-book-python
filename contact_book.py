import difflib   #  استدعاء مكتبة لدعم البحث الذكي (البونص 2) (الاسماء المتشابهة)

contacts = {}

def show_menu():
    print("\nWelcome to Address Book")
    print("1. Add new contact")
    print("2. Search by name")
    print("3. Search by number")
    print("4. Delete contact by name")
    print("5. Delete contact by number")
    print("6. Show all contacts")
    print("7. Exit")
    return input("Enter your choice: ")

def add_contact():
    name = input("Enter name: ")
    contact_type = input("Enter type (Family, Personal, Work, Other): ")
    number = input("Enter number: ")

    # التحقق من صحة النوع
    if contact_type not in ["Family", "Personal", "Work", "Other"]:
        contact_type = "Other"
        print("Invalid type! Set as 'Other'.")

    # التأكد أن الرقم غير مكرر
    for contact in contacts:
        if number in contacts[contact]["numbers"]:
            print("Number already exists!")
            return

    # Bonus 1: دعم أكثر من رقم لنفس الاسم
    if name in contacts:
        contacts[name]["numbers"].append(number)
        print('name already existes ! namber add to' , name ,"successfully!")
    else:
        contacts[name] = {
            "type": contact_type,
            "numbers": [number]
        }

        print("Contact added successfully!")

def search_by_name():
    search = input("Enter name to search: ")
    results = []

    # البحث العادي
    for name in contacts:
        if search.lower() in name.lower():
            results.append(name)

    # Bonus 2: البحث الذكي عن الأسماء المشابهة
    if not results:
        results = difflib.get_close_matches(search, contacts.keys(), n=3, cutoff=0.6)

    if results:
        for name in results:
            print("Name:", name)
            print("Type:", contacts[name]["type"])
            print("Numbers:", ", ".join(contacts[name]["numbers"]))
            print("----------------------")
    else:
        print("No contacts found.")

def search_by_number():
    search = input("Enter number to search: ")

    for name in contacts:
        if search in contacts[name]["numbers"]:
            print("Name:", name)
            print("Type:", contacts[name]["type"])
            print("Numbers:", ", ".join(contacts[name]["numbers"]))
            return

    print("Number not found.")

def delete_by_name():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

def delete_by_number():
    number = input("Enter number to delete: ")

    for name in contacts:
        if number in contacts[name]["numbers"]:
            contacts[name]["numbers"].remove(number)
            print("Number deleted successfully!")
            return

    print("Number not found.")

def show_all():
    if not contacts:
        print("No contacts stored.")
    else:
        for name in contacts:
            print(name, contacts[name]["type"], ", ".join(contacts[name]["numbers"]) , sep="-")
            print("-------------------------------")

# البرنامج الرئيسي
while True:
    choice = show_menu()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_by_name()
    elif choice == "3":
        search_by_number()
    elif choice == "4":
        delete_by_name()
    elif choice == "5":
        delete_by_number()
    elif choice == "6":
        show_all()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
