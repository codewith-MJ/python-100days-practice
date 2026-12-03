from art import logo, vs
from game_data import data
import random

def format_data(compare):
    """Format the account data into printable format"""
    compare_name = compare["name"]
    compare_descr = compare["description"]
    compare_country = compare["country"]

    return f"{compare_name}, a {compare_descr}, from {compare_country}."


def check_answer(user_answer, a_followers, b_followers):
    """Take a user's guess and the follower counts and returns if they got it right."""
    if a_followers > b_followers:
        return user_answer == "a"
    else:
        return user_answer == "b"


# print logo
print(logo)
compare_b = random.choice(data)
final_score = 0
game_should_continue = True

while True:
    compare_a = compare_b
    compare_b = random.choice(data)

    if compare_a == compare_b:
        compare_b = random.choice(data)

    # print their info
    print(f"Compare A: {format_data(compare_a)}")
    print(vs)
    print(f"Against B: {format_data(compare_b)}")

    # get user answer
    user_answer = input("Who has more followers? Type 'A' or 'B': ").lower()

    print("\n" * 20)
    print(logo)

    a_followers = compare_a["follower_count"]
    b_followers = compare_b["follower_count"]

    is_correct = check_answer(user_answer, a_followers, b_followers)

    if is_correct:
        final_score += 1
        print(f"You're right! Current score: {final_score}")
    else:
        # Lose. End the game.
        game_should_continue = False
        print(f"Sorry that's wrong. Final score: {final_score}")
