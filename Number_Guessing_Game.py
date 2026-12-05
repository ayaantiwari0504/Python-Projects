choice = input("Do you want to play Number guessing game? (yes/no): ")
while choice == "yes" and "Yes":
    import random
    a = int(input("Enter the maximum number for the game: "))
    number = random.randint(1, a)
    guess = int(input("Guess the number between 1 and " + str(a) + ": "))
    if guess == number:
        print("You guessed it right!")
    else:
        print("You guessed it wrong!")
    choice = input("Do you want to play Number guessing game again? (yes/no): ")
