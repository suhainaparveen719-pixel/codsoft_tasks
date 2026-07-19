import random

print("===== ROCK PAPER SCISSORS GAME =====")

choices = ["rock", "paper", "scissors"]

user = input("Enter rock, paper, or scissors: ").lower()

computer = random.choice(choices)

print("Computer chose:", computer)

if user not in choices:
    print("Invalid choice! Please enter rock, paper, or scissors.")
elif user == computer:
    print("It's a tie!")
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("Congratulations! You win!")
else:
    print("Computer wins!")
