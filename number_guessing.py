import random
low, high = 1, 100
answer = random.randint(low, high)

guesses = 0
is_running = True

while is_running:
    print(f"Guess a number between {low} and {high}")
    guess = input("Enter a number: ")
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess < answer:
            print("Too low!")
        elif guess > answer:
            print("Too high!")
        else:
            print(f"You got it! The answer is {answer}")
            print(f"You got it in {guesses} guesses!")
            is_running = False
    else:
        print("Input is not valid!")
        print("Please enter a number between 1 and 100")