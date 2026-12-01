from art import logo

print(logo)
bid_continue = True
bid_info = {}
highest_bid = 0
highest_bidder = ""

# TODO-4: Compare bids in dictionary
def find_highest_bidder(bid_info):
    for bidder in bid_info:
        if bid_info[bidder] > highest_bid:
            highest_bid = bid_info[bidder]
            highest_bidder = bidder

    print(f"The winner is {highest_bidder} with a bid of ${highest_bid}")

while bid_continue:

    # TODO-1: Ask the user for input
    name = input("What is your name?: ")
    bid = int(input("What is your bid?: $"))

    # TODO-2: Save data into dictionary {name: price}
    bid_info[name] = bid

    # TODO-3: Whether if new bids need to be added
    any_other_bidders = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    if any_other_bidders == "no":
        bid_continue = False
        find_highest_bidder(bid_info)
    elif any_other_bidders == "yes":
        print("\n" * 20)


