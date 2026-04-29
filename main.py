import random
import tkinter as tk
from tkinter import messagebox


def play(user_choice: str) -> None:
    """Execute one round of the game and show the result in a message box.

    Args:
        user_choice: The choice made by the user ("stone", "paper" or "scissor").
    """
    computer = random.choice(["stone", "paper", "scissor"])
    if user_choice == computer:
        result = "It's a tie!"
    elif (user_choice == "stone" and computer == "scissor") or \
         (user_choice == "paper" and computer == "stone") or \
         (user_choice == "scissor" and computer == "paper"):
        result = "You win!"
    else:
        result = "Computer wins!"
    messagebox.showinfo("Result", f"Computer chose: {computer}\n{result}")


root = tk.Tk()
root.title("🪨 Stone Paper ✂️ Scissor")
root.configure(bg="#2b2b2b")
root.geometry("360x200")

label = tk.Label(root, text="Choose your move:", font=("Helvetica", 14, "bold"), bg="#2b2b2b", fg="#ffffff")
label.pack(pady=15)

button_frame = tk.Frame(root, bg="#2b2b2b")
button_frame.pack(pady=10)

choices_config = {
    "stone": {"text": "🪨 Stone", "bg": "#8B4513", "fg": "white"},
    "paper": {"text": "📄 Paper", "bg": "#f0f0f0", "fg": "black"},
    "scissor": {"text": "✂️ Scissor", "bg": "#708090", "fg": "white"}
}

for choice, config in choices_config.items():
    btn = tk.Button(
        button_frame, 
        text=config["text"], 
        width=10, 
        font=("Helvetica", 11, "bold"),
        bg=config["bg"], 
        fg=config["fg"],
        activebackground="#555555",
        activeforeground="white",
        cursor="hand2",
        command=lambda c=choice: play(c)
    )
    btn.pack(side="left", padx=8)

root.mainloop()
