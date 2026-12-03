from coffee_data import MENU
# TODO - Prompt user by asking What would you like?

def is_resource_sufficient(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True


def process_coins():
    print("Please insert coins.")
    total = int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?: ")) * 0.10
    total += int(input("how many nickles?: ")) * 0.05
    total += int(input("how many pennies?: ")) * 0.01
    return total


def is_transaction_successful(inserted_money, drink_cost):
    if inserted_money >= drink_cost:
        change = round(inserted_money - MENU[user_coffee]['cost'], 2)
        print(f"Here is ${change} dollars in change.")
        global money
        money += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded")
        return False

def make_coffee(coffee, ingredients):
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"Here is your {coffee} ☕️. Enjoy!")


is_on = True
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
money = 0

while is_on:
    user_coffee = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if user_coffee == "off":
        is_on = False
    elif user_coffee == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${money}")
    else:
        user_drink_ingredients = MENU[user_coffee]["ingredients"]
        if is_resource_sufficient(user_drink_ingredients):
            received_money = process_coins()
            if is_transaction_successful(received_money, MENU[user_coffee]["cost"]):
                make_coffee(user_coffee, user_drink_ingredients)


