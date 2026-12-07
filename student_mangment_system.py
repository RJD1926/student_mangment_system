std = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter your choice:")

    if choice == '1':
        name = input("Enter student name:")
        std.append(name)
        print("student added successfully.")

    elif choice == '2':
        print("list of students:")
        for stud in std:
            print(stud)
    elif choice == '3':
        print("Thank You for using the student management system.")
        break
    else:
        print("Invalid choice. Please try again.")  
