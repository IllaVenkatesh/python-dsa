num = int(input("Enter a number from 1 to 5: "))
match num: 
    case 1:
        print("Apple")
    case 2:
        print("Banana")
    case 3:
        print("Mango")
    case 4:
        print("Orange")
    case 5:
        print("grapes")
    case _:
        print("Invalid number")
