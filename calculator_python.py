
while True:
    number=input("Please input a number ")
    if number.upper() =="Q":
        break
    if number.isdigit():
        number=int(number)
        operation=input(f"Perfect! Now please choose the operation you want to perform :/,*,-,+ ")
        while True:
            if operation=="*" or operation=="/" or operation =="-" or operation =="+":
                
                while True:
                    second_number=input("Nice! Now enter your another number! ")
                    if second_number.isdigit():
                        second_number=int(second_number)
                        total=str(number)+operation+str(second_number)
                        print("Your answer is ",eval(total))
                        break 
                    else:
                        print("Please input a number ")
                        second_number=input("Now enter your another number! ")
                        continue
            else:
                print("Please enter a valid operator! ")
                operation=input(f"Perfect! Now please choose the operation you want to perform :/,*,-,+ ")
                continue
            break
    else:
        print("Please enter a number! ")
