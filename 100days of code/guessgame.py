import random
print("""Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 5 chances to guess the correct number.""")

print("""Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)
 """)

user_choice = int(input("Enter your choice: "))



if user_choice == 1:
    chances = 10
    print("""Great! You have selected the Easy level.
Let's start the game!""")

elif user_choice == 2:
    chances = 5
    print("""Great! You have selected the Medium difficulty level.
Let's start the game!""")
    
elif user_choice == 3:
    chances = 3
    print("""Great! You have selected the Hard difficulty level.
Let's start the game!""")
    
else:
    print("Not in the choices.")
    exit()
print("GAME START")
computer_number = random.randint(1, 100)
user_tries = 0
while user_tries < chances:
    guess = int(input("Make a guess:"))

    if guess > 100 or guess < 1:
        print("Invalid! Guess number 1 to 100 only")
    if guess == computer_number:
        print("You win!")
        break

    if guess > computer_number:
        print(f"Incorrect! The number is less than {guess}")

    else:
        print(f"Incorrect! The number is greater than {guess}")

    user_tries += 1
print("You are out of chances.")
print(f"The Number is {computer_number}")

