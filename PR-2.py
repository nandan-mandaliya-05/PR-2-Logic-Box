print("Welcome to the Pattern Generator and Number Analyzer!")

while True:
    print("\nSelect an option:")
    # Options
    first = "1. Generate a Pattern"
    second = "2. Analyze a Range of Numbers"
    third = "3. Exit"
    print(first)
    print(second)
    print(third)
    
    choice = input("Enter your choice: ")
    
    if choice == "1" or choice == first:
        num_pattern = int(input("\nEnter the number of rows for the pattern: "))
        print("\nPattern:")
        for i in range(1,num_pattern+1):
            print("*"*i,end="")
            print()
    
    elif choice == "2" or choice == second:
        start_num = int(input("\nEnter the start of Range: "))
        end_num = int(input("Enter the end of Range: "))
        for i in range(start_num,end_num+1):
            if i%2 == 0:
                print(f"Number {i} is Even")
            else:
                print(f"Number {i} is Odd")  
    
    elif choice == "3" or choice == third:
        print("Exiting the program. Goodbye!")
        break
                  
        



