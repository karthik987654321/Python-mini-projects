name = input("Type your name: ")
print("Welcome", name, "to this adventure")

answer = input("You are ona dirt road, it has come to an end and you can go left or right. WHICH way would you like to go? ").lower()

if answer == "left":
    answer = input("You come to a river, and you can walk around it or swim accross? Type walk to walk around or swim to swim accross: ").lower()

    if answer == "swim":
        print("You swam acrros and were eaten by an alligator.")
    elif answer == 'walk':
        print("You walked for many miles,ran out of water and you lost the game.")
    else:
        print('Not a valid option, you lose')

elif answer == "right":
    print("You come to a bridge, it looks wobbly, do you want to cross it or head back(corss/back)?").lower()
    if answer == "back":
        print("You go back to the main road and lose")
    elif answer == 'cross':
        print("You cross the bridge and meet a stranger, Do you talk to them (yes/no)?").lower()
        if answer == "yes":
            print("You talk to the stranger and they give you gold you WIN!")

        elif answer =="no":
            print("You ignore the stranger and they are offended and you lose ")
        else: 
            print('Not a valid option, you lose')
    else:
        print('Not a valid option, you lose')
else:
    print('Not a valid option, you lose')
print("thank you for trying", name)