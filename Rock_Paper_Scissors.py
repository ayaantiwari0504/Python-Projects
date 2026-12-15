import tkinter as tk
import random

lol = tk.Tk()
lol.geometry("400x400")
lol.maxsize(400, 400)
lol.minsize(400, 400)

ksi = tk.Label(lol, text="Enter Rock, Paper or Scissors")
ksi.pack()

player_input = tk.Entry(lol)
player_input.pack()

def game():
    choices = ["Rock", "Paper", "Scissors"]
    player = player_input.get()
    computer = random.choice(choices)

    if player not in choices:
        computer_result.config(text="Please enter Rock, Paper or Scissors.")
        return

    if player == computer:
        result = "It's a tie!"
    elif (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")
    ):
        result = f"You win! {player} beats {computer}."
    else:
        result = f"You lose! {computer} beats {player}."

    computer_result.config(text=f"Computer chose: {computer}")
    result_label.config(text=result)
    
cd = tk.Button(lol, text="Ready", command=game)
cd.pack()

computer_result = tk.Label(lol, text="Computer chose:")
computer_result.pack()

result_label = tk.Label(lol, text="Result will appear here")
result_label.pack()

lol.mainloop()
