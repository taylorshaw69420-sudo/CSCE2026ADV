# Lab 02: Shape Area Calculator using functions

import math


### FUNCTIONS ###
def circle_area(radius):
    return math.pi * (radius ** 2)


def rectangle_area(length, width):
    return length * width


def triangle_area(base, height):
    return 0.5 * base * height


### USER INTERACTION ###
while True:
    print("\nSelect a shape to calculate its area:")
    print("1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ").strip().lower()

    if choice in ('1', 'circle'):
        try:
            r = float(input("Enter the radius: "))
            print("The area of the circle is {:.4f}".format(circle_area(r)))
        except ValueError:
            print("Invalid number entered.")
    elif choice in ('2', 'rectangle'):
        try:
            l = float(input("Enter the length: "))
            w = float(input("Enter the width: "))
            print("The area of the rectangle is {:.4f}".format(rectangle_area(l, w)))
        except ValueError:
            print("Invalid number entered.")
    elif choice in ('3', 'triangle'):
        try:
            b = float(input("Enter the base: "))
            h = float(input("Enter the height: "))
            print("The area of the triangle is {:.4f}".format(triangle_area(b, h)))
        except ValueError:
            print("Invalid number entered.")
    elif choice in ('4', 'q', 'quit'):
        print("Goodbye.")
        break
    else:
        print("Invalid selection. Please choose 1, 2, 3, or 4.")
