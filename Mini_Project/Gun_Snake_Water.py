import random

computer=random.choice([-1,0,1])
youst=input("Enter your Choice = ")

youdict={"s":1 , "w":-1 ,"g":0}
reversedict={1:"s" , -1:"w" , 0:"g"}


if youst not in youdict :
    print("Invalid choice")
else:
    you = youdict[youst]
    
    print(f"You choose : {reversedict[you]}\ncomputer choose : {reversedict[computer]}")

    if(computer==you):
        print("Draw")
    else:
        if(computer==1 and you==-1):
            print("You loose!")
        elif(computer==1 and you==0):
            print("You win!")
        elif(computer==-1 and you==1):
            print("You win!")
        elif(computer==-1 and you==0):
            print("You Loose")
        elif(computer==0 and you==1):
            print("You Loose")
        elif(computer==0 and you==-1):
            print("You win")
        else:
            print("Something wrong")

