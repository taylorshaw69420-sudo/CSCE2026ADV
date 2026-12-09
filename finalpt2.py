import random


def flip_coin():
    return random.choice(["Heads", "Tails"])


def roll_d6():
    return random.randint(1, 6)


def roll_d20():
    return random.randint(1, 20)


def pick_card():
    ranks = [
        "Ace", "2", "3", "4", "5", "6", "7",
        "8", "9", "10", "Jack", "Queen", "King",
    ]
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    return f"{random.choice(ranks)} of {random.choice(suits)}"


# User interaction
print("Select an option:", flush=True)
print("1. Flip a coin", flush=True)
print("2. Roll a 6-sided die (d6)", flush=True)
print("3. Roll a 20-sided die (d20)", flush=True)
print("4. Pick a card", flush=True)
print("5. Quit", flush=True)

while True:
    choice = input("\n[1] Coin | [2] d6 | [3] d20 | [4] Card | [5] Quit\nEnter your choice (1-5): ").strip()

    if choice == "1":
        print(f">>> Coin flip: {flip_coin()}", flush=True)
    elif choice == "2":
        print(f">>> 6-sided die: {roll_d6()}", flush=True)
    elif choice == "3":
        print(f">>> 20-sided die: {roll_d20()}", flush=True)
    elif choice == "4":
        print(f">>> Card drawn: {pick_card()}", flush=True)
    elif choice == "5":
        print("Goodbye.", flush=True)
        break
    else:
        print("Invalid selection. Enter a number from 1 to 5.", flush=True)