emails = {}

while True:
    print("\n1. Add Student Email")
    print("2. View All Emails")
    print("3. Search Email")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        email = input("Enter email: ")
        emails[name] = email
        print("Email added successfully")

    elif choice == 2:
        for name, email in emails.items():
            print(name, ":", email)

    elif choice == 3:
        name = input("Enter student name: ")
        if name in emails:
            print("Email:", emails[name])
        else:
            print("Student not found")

    elif choice == 4:
        break

    else:
        print("Invalid choice")