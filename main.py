import random

choices = ["stone", "paper", "scissor"]

while True:
    user = input("Enter Stone, Paper or Scissor: ").strip().lower()
    if user in choices:
        break
    print("Invalid input! Please type stone, paper, or scissor.")

computer = random.choice(choices)

print("Computer chose:", computer)

if user == computer:
    print("It's a tie!")

elif (user == "stone" and computer == "scissor") or \
     (user == "paper" and computer == "stone") or \
     (user == "scissor" and computer == "paper"):
    print("You win!")

elif user in choices:
    print("Computer wins!")

# This case cannot occur because input validation ensures a valid choice
