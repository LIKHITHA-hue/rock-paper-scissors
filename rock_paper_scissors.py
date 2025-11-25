import random

print("Rock–Paper–Scissors Game!")
print("Choose one: rock, paper, or scissors")

choices = ["rock", "paper", "scissors"]

while True:
    user_choice = input("Your choice: ").lower()
    
    if user_choice not in choices:
        print("Invalid choice! Try again.")
        continue
    
    computer_choice = random.choice(choices)
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")
    else:
        print("You lose!")

    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye dawg!")
        break
