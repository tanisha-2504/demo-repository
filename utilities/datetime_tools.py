import datetime,time

def datetime_menu():
    while True:
        print('''Datetime and Time Operations:
        1. Display current date and time
        2. Calculate difference between two dates/times
        3. Format date into custom format
        4. Stopwatch
        5. Countdown Timer
        6. Back to Main Menu''')

        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("\nCurrent Date and Time:",datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            print("-----------------------------------")
        
        elif choice == "2":
            first = input("\nEnter the first date (YYYY-MM-DD): ")
            second = input("\nEnter the second date (YYYY-MM-DD): ")  

            date1 = datetime.datetime.strptime(first,"%Y-%m-%d").date()
            date2 = datetime.datetime.strptime(second,"%Y-%m-%d").date()  

            print("Difference:",abs((date2-date1).days),"days")
            print("-----------------------------------")

        elif choice == "3":
            date_text = input("\nEnter date(YYYY-MM-DD): ")
            date_value = datetime.datetime.strptime(date_text,"%Y-%m-%d")
            print("Formated Dates:",date_value.strftime("%d-%m-%Y"))
            print("-----------------------------------")

        elif choice == "4":
            input("\nPress Enter to start stopwatch")    
            start = time.time()
            input("press enter to stop stopwatch")
            print("Elapsed Time:",round(time.time()-start,2),"seconds")
            print("-----------------------------------")

        elif choice == "5":
            seconds = int(input("\nEnter countdown time in seconds: "))
            while seconds > 0:
                print(seconds)
                time.sleep(1)
                seconds = seconds-1 
            print("Time's up!")
            print("-----------------------------------")

        elif choice == "6":
            break
        else:
            print("Invalid choice! Please try again!")    
                   

            

