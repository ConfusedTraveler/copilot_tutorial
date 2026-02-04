import tkinter as tk
import random
from tkinter import messagebox

# Choices
CHOICES = ['Rock', 'Paper', 'Scissors']

# Game logic
def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (
        (user == 'Rock' and computer == 'Scissors') or
        (user == 'Paper' and computer == 'Rock') or
        (user == 'Scissors' and computer == 'Paper')
    ):
        return "You win!"
    else:
        return "You lose!"

# GUI setup
def play(user_choice):
    computer_choice = random.choice(CHOICES)
    result = determine_winner(user_choice, computer_choice)
    result_label.config(text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n{result}")

def reset():
    result_label.config(text="Make your choice!")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x250")

label = tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 14))
label.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

for choice in CHOICES:
    btn = tk.Button(button_frame, text=choice, width=10, font=("Arial", 12),
                   command=lambda c=choice: play(c))
    btn.pack(side=tk.LEFT, padx=5)

result_label = tk.Label(root, text="Make your choice!", font=("Arial", 12), fg="blue")
result_label.pack(pady=20)

reset_btn = tk.Button(root, text="Reset", command=reset, font=("Arial", 10))
reset_btn.pack()

root.mainloop()
