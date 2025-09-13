import random

options = ["rock", "paper", "scissor"]
my_wins = 0
computer_wins = 0

while True:
    user_input = input("Enter Rock/Paper/Scissor and Q to Quit: ").lower()

    if user_input == "q":
        break

    if user_input not in options:
        continue
    
    random_num = random.randint(0,2)
    computer_pick = options[random_num]

    print("You picked", user_input,".")
    print("Computer pick", computer_pick, ".")
    if user_input == "rock" and computer_pick == "scissor":
        print("You won!.")
        my_wins += 1
        continue
    elif user_input == "paper" and computer_pick == "rock":
        print("You won!.")
        my_wins += 1
        continue
    elif user_input == "scissor" and computer_pick == "paper":
        print("You won!.")
        my_wins += 1
        continue
    else:
        print("computer won!.")
        computer_wins += 1
        continue

print("You won", my_wins, "times.")
print("Computer won", computer_wins, "times.")
print("Good Bye!.")