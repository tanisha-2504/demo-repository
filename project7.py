import datetime,math,uuid,random,time
from utilities import datetime_tools,math_tools,random_tools,file_tools

def explore_module():
    print("Explore Module Attributes:")
    module_name = input("Enter module name to explore: ")

    if module_name == "datetime":
        module = datetime
    elif module_name == "time":
        module = time
    elif module_name == "math":
        module = math
    elif module_name == "random":
        module = random   
    elif module_name == "uuid":
        module = uuid
    elif module_name == "datetime_tools":
        module = datetime_tools
    elif module_name == "math_tools":
        module = math_tools
    elif module_name == "random_tools":
        module = random_tools
    elif module_name == "file_tools":
        module = file_tools
    else:
        print("Module not found!")
        return

    print("Available Attributes in",module_name,"module:")
    print(dir(module))                                    
                                    
def main():
    while True:
        print("\n-----------------------------------")
        print("Welcome to Multi-Utility Toolkit")  
        print("-----------------------------------")   
        print('''choose an option:
        1. Datetime and Time Operations
        2. Mathematical Operations
        3. Random Data Generations
        4. Generate Unique Identifiers(UUID)
        5. File Operations(Custom Module)
        6. Explore Module Atrributes(dir())
        7. Exit
        -----------------------------------''')   

        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_tools.datetime_menu()
        elif choice == "2":
            math_tools.math_menu()
        elif choice == "3":
            random_tools.random_menu()
        elif choice == "4":
            print("\nGenerate Unique Identifiers:")
            print("\nGenerated UUID:",uuid.uuid4())
        elif choice == "5":
            file_tools.file_menu()
        elif choice == "6":
            explore_module() 
        elif choice == "7":
            print("-----------------------------------")
            print("Thank you for using the Multi-Utility Toolkit!")
            print("-----------------------------------")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__=="__main__":
    main()
