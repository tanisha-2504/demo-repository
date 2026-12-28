import numpy as np

class DataAnalytics:

    def __init__(self):
        self.array = None

    def create_array(self):
        print('''\nSelect the type of array to create:
        1. 1D Array
        2. 2D Array
        3. 3D Array''')

        choice = int(input("Enter your choice: "))

        if choice == 1:
            n = int(input("Enter the number of elements: "))
            values = list(map(int,input("Enter elements separated by space: ").split()))  
            self.array = np.array(values)

        elif choice == 2:
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            print(f"Enter {rows * cols} elements for the array separated by space: ")
            values = list(map(int, input().split()))
            self.array = np.array(values).reshape(rows, cols)

        elif choice == 3:
            layers = int(input("Enter the number of layers: "))
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            print(f"Enter {layers * rows * cols} elements separated by space: ")
            values = list(map(int, input().split()))
            self.array = np.array(values).reshape(layers, rows, cols)

        else:
            print("Invalid choice!")
            return

        print("\nArray created successfully:")
        print(self.array)
        self.array_operations()

    def array_operations(self):
        while True:
            print('''\nChoose an opertation:
            1. Indexing
            2. Slicing
            3. Go Back''')  

            choice = int(input("Enter your choice: "))

            if choice == 1:
                index = tuple(map(int, input("Enter index positions separated by space: ").split()))
                print("Selected Element:", self.array[index])

            elif choice == 2:
                if self.array.ndim == 1:
                    start = int(input("Enter start: "))
                    end = int(input("Enter end: "))
                    print("Sliced Array:")
                    print(self.array[start:end])    

                elif self.array.ndim == 2:
                    row = input("Enter the row range (start:end): ")
                    col = input("Enter the column range (start:end): ")

                    r1, r2 = map(int, row.split(":"))
                    c1, c2 = map(int, col.split(":"))

                    print("Sliced Array:")
                    print(self.array[r1:r2, c1:c2])

                else:
                    start = int(input("Enter starting layer: "))
                    end = int(input("Enter ending layer: "))
                    print("Sliced Array:")
                    print(self.array[start:end])

            elif choice == 3:
                break

            else:
                print("Invalid choice!")

    def mathematical_operations(self):
        print('''\nChoose a mathemtical operation:
        1. Addition
        2. Subtraction
        3. Multiplication
        4. Division''')

        choice = int(input("Enter your choice: "))

        print(f"\nEnter the same-size array elements ({self.array.size} elements separated by space):")
        values = list(map(int, input().split()))

        arr2 = np.array(values).reshape(self.array.shape)

        print("\nOriginal Array:")
        print(self.array)

        print("\nSecond Array:")
        print(arr2)

        if choice == 1:
            result = self.array + arr2
            print("\nResult of Addition:")

        elif choice == 2:
            result = self.array - arr2
            print("\nResult of Subtraction:")

        elif choice == 3:
            result = self.array * arr2
            print("\nResult of Multiplication:")

        elif choice == 4:
            result = self.array / arr2
            print("\nResult of Division:")

        else:
            print("Invalid choice!")
            return

        print(result)

    def combine_split(self):
        print('''\nChoose an option:
        1. Combine Arrays
        2. Split Array''')

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print(f"\nEnter the elements of another array to combine ({self.array.size} elements separated by space):")
            values = list(map(int, input().split()))

            arr2 = np.array(values).reshape(self.array.shape)

            print("\nOriginal Array:")
            print(self.array)

            print("\nSecond Array:")
            print(arr2)

            result = np.concatenate((self.array, arr2), axis=0)

            print("\nCombined Array (Vertical Stack):")
            print(result)
    
        elif choice == 2:
            result = np.array_split(self.array, 2)

            print("\nOriginal Array:")
            print(self.array)

            print("\nSplit Arrays:")
            print(result[0])
            print(result[1])

        else:
            print("Invalid choice!")

    def search_sort_filter(self):
        print('''\nChoose an option:
        1. Search a value)
        2. Sort the array)
        3. Filter values''')

        choice = int(input("Enter your choice: "))

        print("\nOriginal Array:")
        print(self.array)

        if choice == 1:
            value = int(input("\nEnter value to search: "))

            if value in self.array:
                print("Value found in array.")
            else:
                print("Value not found in array.")

        elif choice == 2:
            result = np.sort(self.array, axis=-1)

            print("\nSorted Array:")
            print(result)
            print("(Sorting applied row-wise.)")

        elif choice == 3:
            value = int(input("\nEnter value to filter (greater than): "))
            result = self.array[self.array > value]

            print("\nFiltered Array:")
            print(result)

        else:
            print("Invalid choice!")     

    def statistics(self):
        print('''\nChoose an operation:
        1. Sum
        2. Mean
        3. Median
        4. Standard Deviation
        5. Variance''')    

        choice = int(input("Enter your choice: "))

        if choice == 1: 
            print("Sum:", np.sum(self.array))

        elif choice == 2:
            print("Mean:", np.mean(self.array))

        elif choice == 3:
            print("Median:", np.median(self.array))

        elif choice == 4:
            print("Standard Deviation:", np.std(self.array))

        elif choice == 5:
            print("Variance:", np.var(self.array))

        else:
            print("Invalid choice!")    

    @classmethod
    def project_name(cls):
        return "NumPy Analyzer"

    @staticmethod
    def about_project():
        return "Array operations using NumPy."

obj = DataAnalytics()

while True:
    print("\n========== NUMPY ANALYZER ==========")
    print("1. Create Array")
    print("2. Mathematical Operations")
    print("3. Combine and Split Arrays")
    print("4. Search, Sort and Filter")
    print("5. Aggregates and Statistics")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        obj.create_array()

    elif choice == 2:
        obj.mathematical_operations()

    elif choice == 3:
        obj.combine_split()

    elif choice == 4:
        obj.search_sort_filter()

    elif choice == 5:
        obj.statistics()

    elif choice == 6:
        print("\nThank you for using NumPy Analyzer!")
        break

    else:
        print("Invalid choice!")    
    