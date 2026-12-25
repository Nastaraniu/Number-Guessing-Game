import random

Lucky_Number = random.randint(1,20)

for x in range(3):
    Question =int(input("Guess the number:"))
    print("")
    
    if Question == Lucky_Number:
        print("Well done.👏")
        break

    elif x==2 :
        print("You lost. 😢 ")
        print("")

        print(f"The number is {Lucky_Number}.")
        print("")

    elif Question < Lucky_Number:
        print("Go higher!")
        print("")

    elif Question > Lucky_Number:
        print("GO lower!")
        print("")
        
    elif x==2 :
        print("The game is  over.")
                
