# The purpose of this assignment is to demonstrate mastery of creating and calling functions

# imports section
import math


# functions section
def add_nums(a, b):
    return a + b


def sub_nums(a, b):
    return a - b


def mul_nums(a, b):
    return a * b


def div_nums(a, b):
    if b == 0:
        return "undefined (cannot divide by zero)"
    return a / b


def pow_nums(a, b):
    return a ** b


def mod_nums(a, b):
    if b == 0:
        return "undefined (cannot modulo by zero)"
    return a % b


def gcd_nums(a, b):
    ia, ib = int(a), int(b)
    if a != ia or b != ib:
        print("Warning: GCD requires integers; inputs altered from ({}, {}) to ({}, {}).".format(a, b, ia, ib))
    return math.gcd(ia, ib)


def lcm_nums(a, b):
    ia, ib = int(a), int(b)
    if a != ia or b != ib:
        print("Warning: LCM requires integers; inputs altered from ({}, {}) to ({}, {}).".format(a, b, ia, ib))
    return math.lcm(ia, ib)


def calculate(a, b, oper):
    oper = oper.strip().lower()
    if oper == 'a':
        print("the sum is {}".format(add_nums(a, b)))
    elif oper == 's':
        print("the difference is {}".format(sub_nums(a, b)))
    elif oper == 'm':
        print("the product is {}".format(mul_nums(a, b)))
    elif oper == 'd':
        print("the quotient is {}".format(div_nums(a, b)))
    elif oper == 'p':
        print("the power is {}".format(pow_nums(a, b)))
    elif oper == 'r':
        print("the remainder is {}".format(mod_nums(a, b)))
    elif oper == 'g':
        print("the greatest common divisor is {}".format(gcd_nums(a, b)))
    elif oper == 'l':
        print("the least common multiple is {}".format(lcm_nums(a, b)))
    else:
        print("invalid operation")


# user interactions section
again = 'y'
while again == 'y':
    try:
        u_a = float(input("Enter a number: "))
        u_b = float(input("Enter a second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue

    u_oper = input(
        "Select an operation: a) add, s) subtract, m) multiply, d) divide, "
        "p) power, r) remainder, g) GCD, l) LCM: "
    )
    calculate(u_a, u_b, u_oper)
    again = input("Would you like to perform another calculation? (y/n): ").strip().lower()
