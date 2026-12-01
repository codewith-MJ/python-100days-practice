print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

final_price = 0

price_small = 15
price_medium = 20
price_large = 25
price_pepperoni_small = 2
price_peperoni_medium_large = 3
price_extra_cheese = 1

if size == "S":
    final_price += price_small
    if pepperoni == "Y":
        final_price += price_pepperoni_small
elif size == "M":
    final_price += price_medium
    if pepperoni == "Y":
        final_price += price_peperoni_medium_large
else:
    final_price += price_large
    if pepperoni == "Y":
        final_price += price_peperoni_medium_large

if extra_cheese == "Y":
    final_price += price_extra_cheese

print(f"Your final bill is: ${final_price}.")
