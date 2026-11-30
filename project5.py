print("Employee Management System")

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Employee(Person):
    def __init__(self,name,age,emp_id,salary):
        super().__init__(name,age)
        self.emp_id = emp_id
        self.salary = salary
    def display(self):
        super().display()
        print("Employee ID:",self.emp_id)
        print("Salary: $",self.salary)

class Manager(Employee):
    def __init__(self,name,age,emp_id,salary,department):
        super().__init__(name,age,emp_id,salary)
        self.department = department
    def display(self):
        super().display()
        print("Department:",self.department)

class Developer(Employee):
    def __init__(self, name, age, emp_id, salary,language):
        super().__init__(name, age, emp_id, salary)      
        self.language = language
    def display(self):
        super().display()
        print("Language:",self.language)  

person = None
employee = None
manager = None

while True:
    print('''Choose a operation:
    1. Create a person
    2. Create an Employee
    3. create a Manager
    4. Show Details
    5. Exit''')

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        person = Person(name,age)
        print(f"Person created with name: {person.name} and age: {person.age}.")

    elif choice == "2":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        employee = Employee(name,age,emp_id,salary)
        print(f"Employee created with name: {employee.name}, age: {employee.age}, ID: {employee.emp_id} and salary: ${employee.salary}.")

    elif choice == "3":
         name = input("Enter Name: ")
         age = int(input("Enter Age: "))
         emp_id = input("Enter Employee ID: ")
         salary = float(input("Enter Salary: "))
         department = input("Enter Department: ")

         manager = Manager(name,age,emp_id,salary,department)
         print(f"Manager created with name: {manager.name}, age: {manager.age}, ID: {manager.emp_id}, salary: ${manager.salary} and department: {manager.department}.")

    elif choice == "4":
        print('''Choose details to show:
        1. Person
        2. Employee
        3. Manager''')

        option = input("Enter your choice: ")

        if option == "1" and person:
            person.display()
        elif option == "2" and employee:
            employee.display()  
        elif option == "3" and manager:
            manager.display()
        else:
            print("NO details found!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")                 




