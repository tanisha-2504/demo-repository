import random
import string

def random_menu():
    while True:
        print('''\nRandom Data Generation: )
        1. Generate Random Number")
        2. Generate Random List")
        3. Create Random Password")
        4. Generate Random OTP")
        5. Back to Main Menu''')

        choice = input("Enter your choice: ")

        if choice == "1":
            low = int(input("\nEnter minimum number: "))
            high = int(input("Enter maximum number: "))
            print("Random Number:", random.randint(low, high))
            print("-----------------------------------")

        elif choice == "2":
            size = int(input("\nEnter list length: "))
            low = int(input("Enter minimum number: "))
            high = int(input("Enter maximum number: "))
            
            values = []
            for i in range(size):
                values.append(random.randint(low, high))

            print("Random List:", values)
            print("-----------------------------------")

        elif choice == "3":
            length = int(input("\nEnter password length: "))
            characters = string.ascii_letters + string.digits + "!@#$%"
            password = ""

            for i in range(length):
                password = password + random.choice(characters)

            print("Generated Password:", password)
            print("-----------------------------------")

        elif choice == "4":
            print("\nGenerated OTP:", random.randint(100000, 999999))
            print("-----------------------------------")
            
        elif choice == "5":
            break
        else:
            print("Invalid choice! Please try again.")