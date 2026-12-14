import math

def math_menu():
    while True:
        print('''\nMathematical Operations:
        1. Calculate Factorial
        2. Solve Compound Interest
        3. Trignometric Calculations
        4. Area of Geometric Shapes
        5. Back to Main Menu''')

        choice = input("Enter your choice: ")

        if choice == "1":
            number = int(input("\nEnter a number: "))
            print("Factorial:",math.factorial(number))
            print("-----------------------------------")

        elif choice == "2":
            principal = float(input("\nEnter principal amount: "))
            rate = float(input("Enter rate of interest(in %): "))
            years = float(input("Enter time(in years): "))

            amount = principal * (1+rate/100) ** years

            print("Compound Interest:",format(amount,".2f")) 
            print("-----------------------------------")

        elif choice == "3":
            degree = float(input("\nEnter angle in degrees: "))
            print("sin:",round(math.sin(math.radians(degree)),4))    
            print("Cos:",round(math.cos(math.radians(degree)),4))
            print("Tan:",round(math.tan(math.radians(degree)),4))
            print("-----------------------------------")

        elif choice == "4":   
            print("\n1.Circle")
            print("2.Rectangle")
            shape = input("Choose shape: ")

            if shape == "1":
                radius = float(input("Enter radius: "))
                print("Area:",round(math.pi*radius*radius,2))

            elif shape == "2":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))
                print("Area:",length*width)

            else:
                print("Invalid choice!")

            print("-----------------------------------") 

        elif choice == "5":
            break
        else:
            print("Invalid choice! Please try again.")   
                         

               