import os
from datetime import datetime, timedelta, timezone

class JournalManager:
    def  __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        entry = input("Enter your journal entry:\n")
        ist = timezone(timedelta(hours=5, minutes=30))
        time = datetime.now(ist).strftime("%d-%m-%Y %I:%M:%S %p")
        
        try:
            with open(self.filename,"a") as file:
                file.write("["+ time +"]\n")
                file.write(entry + "\n\n")
            print("Entry added successfully!")

        except Exception as e:
            print("Error:",e)

    def view_entries(self):
        try:
            with open(self.filename,"r") as file:
                data = file.read()

            if data.strip():
                print("\nYour Journal Entries:")
                print(data)
            else:
                print("No journal entries found. Start by adding a new entry!")
        except FileExistsError:
            print("Error: The journal file does not exist.")
            print("Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied.")

    def search_entry(self):
        keyword = input("Enter keyword to search:")
        try:
            with open(self.filename,"r") as file:
                data = file.read().split("\n\n")
            
            found = False

            for entry in data:
                if keyword.lower() in entry.lower():
                    print("\nMatching Entries:")
                    print(entry)
                    found = True
            if found == False:
                print("Entry not found.")

        except FileNotFoundError:
            print("File not found.")   
        except PermissionError:
            print("Permission denied.")

    def delete_entries(self):
        confirm = input("Do you want to delete all entries? (yes/no):")

        if confirm.lower() == "yes":
            try:
                os.remove(self.filename)
                print("All entries deleted.")
            except FileNotFoundError:
                print("File not found.")
            except PermissionError:
                print("Permission denied.")
        else:
            print("Deletion cancelled.")

    def menu(self):
        while True:
            print("\nWelcome to Personal Journal Manager!")
            print('''Please select an option:
            1.Add a New Entry
            2.View All Entries
            3.Search for an Entry
            4.Delete All Entries
            5.Exit''')

            try:
                choice = int(input("\nEnter your choice:"))

                if choice == 1:
                    self.add_entry()
                elif choice == 2:
                    self.view_entries()
                elif choice == 3:
                    self.search_entry()
                elif choice == 4:
                    self.delete_entries()
                elif choice == 5:
                    print("Thank you for using Personal Journal Manager. Goodbye!")
                    break
                else:
                    print("Invalid option. Please select a valid option from the menu.")

            except ValueError:
                print("Invalid input. Please enter a number.")
            except OSError:
                print("Error:A file operation failed.")

obj = JournalManager()
obj.menu()                         
