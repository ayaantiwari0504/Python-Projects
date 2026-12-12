a = "Rock"
b = "Paper"
c = "Scissors"
import tkinter as tk
noob = tk.Tk()
noob.geometry("400x400")
noob.minsize(350, 350)
noob.maxsize(600, 600)
def rock():
    import random
    d = random.choice([a, b, c])
    if d == ("Scissors") :
       print("You win! Rock beats Scissors.")
    elif d == ("Rock") :
       print("It's a tie!")
    else:
        print("You lose!")
def paper():
    import random
    d = random.choice([a, b, c])
    if d == ("Rock") :
       print("You win! Paper beats Rock.")
    elif d == ("Paper") :
       print("It's a tie!")
    else:
        print("You lose!")
def scissors():
    import random
    d = random.choice([a, b, c])
    if d == ("Paper") :
       print("You win! Scissors beats Paper.")
    elif d == ("Scissors") :
       print("It's a tie!")
    else:
       print("You lose!")


button1 = tk.Button(noob, text="Rock", command=rock)
button1.pack(side=tk.TOP, bg="red", fill=tk.X)
button2 = tk.Button(noob, text="Paper", command=paper, )
button2.pack(anchor=tk.CENTER, bg="red", fill=tk.X)
button3 = tk.Button(noob, text="Scissors", command=scissors)
button3.pack(anchor=tk.CENTER, bg="red", fill=tk.X)
noob.mainloop()
