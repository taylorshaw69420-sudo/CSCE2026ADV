# Lab 04: The Ultimate FIZZBUZZ Solver


def solve_with_for(start, end, div1, div2, word1, word2):
    for n in range(start, end + 1):
        if n % div1 == 0 and n % div2 == 0:
            print(word1 + word2)
        elif n % div1 == 0:
            print(word1)
        elif n % div2 == 0:
            print(word2)
        else:
            print(n)


def solve_with_while(start, end, div1, div2, word1, word2):
    n = start
    while n <= end:
        if n % div1 == 0 and n % div2 == 0:
            print(word1 + word2)
        elif n % div1 == 0:
            print(word1)
        elif n % div2 == 0:
            print(word2)
        else:
            print(n)
        n += 1


# Step 1: Collect and validate inputs
print("Welcome to the Ultimate FIZZBUZZ Solver.")
print("You will choose a number range, two divisors, two replacement strings, and a loop type.")

while True:
    start_num = int(input("Enter the start integer: "))
    end_num = int(input("Enter the end integer: "))
    if start_num < end_num:
        break
    print("Invalid range: start number must be less than end number. Try again.")

while True:
    div1 = int(input("Enter the first positive integer divisor: "))
    div2 = int(input("Enter the second positive integer divisor: "))
    if div1 > 0 and div2 > 0 and div1 != div2:
        break
    print("Invalid divisors: both must be > 0 and not equal to each other. Try again.")

while True:
    word1 = input("Enter the replacement string for {}: ".format(div1)).strip()
    word2 = input("Enter the replacement string for {}: ".format(div2)).strip()
    if word1 and word2 and word1 != word2:
        break
    print("Invalid replacements: both must be non-empty and different from each other. Try again.")

while True:
    loop_type = input("Select loop type ('for' or 'while'): ").strip().lower()
    if loop_type in ('for', 'while'):
        break
    print("Invalid loop type: enter 'for' or 'while'.")

# Step 2: Summarize the challenge
print("\nPrint the numbers {} to {}, one line each, using a {} loop".format(start_num, end_num, loop_type))
print("If any number is evenly divisible by {}, replace that with {}".format(div1, word1))
print("If any number is evenly divisible by {}, replace that with {}".format(div2, word2))
print("If any number is evenly divisible both {} and {}, replace that with {}".format(div1, div2, word1 + word2))
print("Otherwise, print the number (no replacements)\n")

# Step 3: Run the challenge
if loop_type == 'for':
    solve_with_for(start_num, end_num, div1, div2, word1, word2)
else:
    solve_with_while(start_num, end_num, div1, div2, word1, word2)
