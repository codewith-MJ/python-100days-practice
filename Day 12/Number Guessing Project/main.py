from random import randint
from art import logo

EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5

def check_answer(guess, answer, attempt_count):
    if guess == answer:
        print(f"You got it! The answer was {answer}.")
    elif guess > answer:
        print("Too high.\nGuess again.")
        return attempt_count - 1
    else:
        print("Too low.\nGuess again.")
        return attempt_count - 1


def set_difficulty():
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if difficulty == "easy":
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPTS

def play_game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    attempt_count = set_difficulty()
    answer = randint(1, 100)
    guess = 0

    while guess != answer:
        print(f"You have {attempt_count} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        attempt_count = check_answer(guess, answer, attempt_count)

        if attempt_count == 0:
            print("You've run out of guesses. Refresh the page to run again.")
            return

play_game()
