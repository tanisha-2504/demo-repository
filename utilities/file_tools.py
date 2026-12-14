def file_menu():
    while True:
        print('''\nFile Operations: )
        1. Create a new file)
        2. Write to a file)
        3. Read from a file)
        4. Append to a file)
        5. Back to Main Menu''')

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("\nEnter file name: ")
            open(name, "a").close()
            print("File created successfully!")
            print("-----------------------------------")

        elif choice == "2":
            name = input("\nEnter file name: ")
            data = input("Enter data to write: ")
            with open(name, "w") as file:
                file.write(data)
            print("Data written successfully!")
            print("-----------------------------------")

        elif choice == "3":
            name = input("\nEnter file name: ")
            try:
                with open(name, "r") as file:
                    print("File Content:")
                    print(file.read())
            except FileNotFoundError:
                print("File not found!")
            print("-----------------------------------")

        elif choice == "4":
            name = input("\nEnter file name: ")
            data = input("Enter data to append: ")
            with open(name, "a") as file:
                file.write(data)
            print("Data appended successfully!")
            print("-----------------------------------")
            
        elif choice == "5":
            break
        else:
            print("Invalid choice! Please try again.")