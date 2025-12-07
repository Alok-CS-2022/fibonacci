while True:   

    n = int(input("How many Fibonacci numbers? "))

    a = 1   
    b = 0   

    for i in range(n):
        print(a)
        new = a + b
        a = b
        b = new

  
    while True:
        choice = input("Do you want to continue? (1 = yes / 0 = no): ")

        if choice == "1":
            print("Starting again...\n")
            break       

        elif choice == "0":
            print("Goodbye!")
            quit()      
        else:
            print("Invalid input. Please type 1 or 0.")
