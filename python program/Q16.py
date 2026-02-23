import random

# 1. Use a dict for choices
choices = {0: "Rock", 1: "Paper", 2: "Scissors"}

# 2. Track wins with a set (storing the round numbers that were won)
won_rounds = set()

print("--- Rock-Paper-Scissors: Best of 5 ---")

# 3. Loop for 5 rounds
for round_num in range(1, 6):
    print(f"\nRound {round_num}")
    
    try:
        user_input = int(input("Enter 0 for Rock, 1 for Paper, 2 for Scissors: "))
        if user_input not in choices:
            print("Invalid choice! Skipping this round.")
            continue
    except ValueError:
        print("Please enter a number.")
        continue

    user_choice = choices[user_input]
    computer_choice = choices[random.randint(0, 2)]

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Logic to determine winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        print("You win this round!")
        won_rounds.add(round_num) # Adding the round number to the set
    else:
        print("Computer wins this round!")

# Final Results
print("\n--- Game Over ---")
print(f"Total wins: {len(won_rounds)}")
if won_rounds:
    print(f"You won the following rounds: {won_rounds}")
else:
    print("Better luck next time!")