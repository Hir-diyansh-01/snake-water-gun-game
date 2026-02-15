import random
'''
1 for snake
-1 for water
0 for gun
'''
computer = -1
youStr = input("Enter your choice : ")
youDict = {"snake": 1, "water": -1, "gun": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}
you = youDict[youStr]
print(f"Computer chose {reverseDict[computer]} and you chose {reverseDict[you]}") 

if (computer == you):
    print("It's a tie!")

else:
    if (computer ==-1 and you == 1):
        print("You win!")

    elif (computer == -1 and you == 0):
        print("You loose!")

    elif (computer == 1 and you == -1):
        print("You win!")

    elif (computer == 1 and you == 0):
        print("You win !")

    elif (computer == 0 and you == -1): 
        print("You win!")

    elif (computer == 0 and you == 1):
        print("You loose!")

    else:
        print("Something went wrong!")