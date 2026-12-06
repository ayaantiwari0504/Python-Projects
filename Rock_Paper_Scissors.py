 choice = input("Do you want to play Rock, Paper, Scissors? (yes/no): ")
while choice == "yes"or choice == "Yes":
    a = "Rock"
    b = "Paper"
    c = "Scissors"
    import random
    d = random.choice([a, b, c])
    e = input("Choose Rock, Paper, or Scissors: ")
    if d == ("Rock") and e == ("Scissors"):
        print("You lose! Rock beats Scissors.")
    elif d == ("Scissors") and e == ("Paper"):
        print("You lose! Scissors beats Paper.")
    elif d == ("Paper") and e == ("Rock"):
        print("You lose! Paper beats Rock.")
    elif d == ("Rock") and e == ("Rock") or ("rock") or d == ("Scissors") and e == ("Scissors") or ("scissors") or d == ("Paper") and e == ("Paper") or ("paper"):
        print("It's a tie!")
    else:
        print("You win! " + e + " beats " + d + ".")
    choice = input("Do you want to play again? (yes/no): ")

