
import tkinter as tk

root = tk.Tk()
root.geometry("400x400")

# Number inputs
num1 = tk.Entry(root)
num1.pack()

num2 = tk.Entry(root)
num2.pack()

# Function for calculation
def add():
    a = int(num1.get())
    b = int(num2.get())

    result = a + b

    answer.config(text="Answer: " + str(result))

# Result display
answer = tk.Label(root, text="Answer will appear here")
answer.pack()

# Button
btn = tk.Button(root, text="ADD", command=add)
btn.pack()

root.mainloop()

    
    
    