while True:
    largest = 0
    try:
            
        num = int(input("How many numbers: "))
        for i in range(num):
            user = int(input("Enter number: "))
            if user > largest:
                largest = user
    except:
        print("Please enter number only...")
        continue
    print("Largest number is:", largest)

    while True:
        again = (input("Do you wanna find again? (y/n): ")).lower()
        if again == "n":
            print("thank you for using our App")
            exit()
            
        elif again == "y":
            break
            
        else:
            print("you press wrong key")
            continue
            

        

