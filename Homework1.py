# Your assignment is to create a random password generator
# This assignment makes use of: random, lists, strings, loops, nested loops

import random

# Full character pools: all 26 lowercase letters, all 26 uppercase letters, digits 0-9.
# No letters or digits are excluded so the full alphanumeric keyspace is available.
lowers = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
]
uppers = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
]
nums = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
# Included common URL/form-safe special symbols.
# Excluded whitespace, quotes (', ", `), and backslash (\) to avoid shell and form escaping issues.
specials = ['!', '@', '#', '$', '%', '^', '&', '*', '-', '_', '+', '=', '?']

char_pools = [lowers, uppers, nums, specials]


def generate_password(length):
    password = ""
    for _ in range(length):
        pool = random.choice(char_pools)
        password += random.choice(pool)
    return password


while True:
    while True:
        raw_len = input("How many characters long should the password be? ").strip()
        if raw_len.isdigit() and int(raw_len) > 0:
            pw_length = int(raw_len)
            break
        print("Please enter a positive whole number.")

    print("Here are 3 random passwords of that length. Choose any that you like.")
    for _ in range(3):
        print(generate_password(pw_length))

    again = input("Would you like to generate another set of passwords? (y/n): ").strip().lower()
    if again != 'y':
        print("Goodbye.")
        break
