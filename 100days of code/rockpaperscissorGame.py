import random

print("ROCK * SCISSOR * PAPER")
print("PICK ROCK/PAPER OR SCISSORS ")


tries = 0

losses = 0
wins = 0
ties = 0


while tries < 10:

    user_choice = input("Pick: ").lower()
    choices = ["rock", "paper", "scissors"]

    #check if the user pick is valid
    if user_choice not in choices:
        print("Your choice is nvalid")
        continue
    computer_pick = random.choice(choices)
    print(computer_pick)

    #conditions
    if user_choice == computer_pick:
        print("TIE")
        ties += 1

    elif (
        (user_choice == "scissors" and computer_pick == "rock")
        or(user_choice == "paper" and computer_pick == "scissors") 
        or(user_choice == "rock" and computer_pick == "paper")
          ):
        
        print("YOU LOSE.")
        losses += 1

    else:
        print("You win")
        wins += 1
    tries += 1

#final score
print("SCORES\n")
print(f"Wins: {wins}")
print(f"Looses: {losses}")
print(f"Ties: {ties}")

#results
if wins > losses:
    print("Congratulations! You win.")
elif losses > wins:
    print("Oops! You are loser.")
else:
    print("Ties")