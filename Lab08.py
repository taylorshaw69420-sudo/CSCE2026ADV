# The purpose of this lab is to demonstrate mastery of Python classes and code comprehension

### PART 1 ###
# Complete the "to-do" items below
# TODO: 1.1 Create a Person class in Python that satisfies the instance below
# hint: no class functions needed, just properties (members)
class Person:
    def __init__(self, first_name, last_name, job_title, email, state):
        self.first_name = first_name
        self.last_name = last_name
        self.job_title = job_title
        self.email = email
        self.state = state

# Instance: first name, last name, job title, email address, state
mr_Bailey = Person("Robert", "Bailey", "Instructor", "baileyrt@cse.sc.edu", "SC")


# TODO: 1.2 use clues in the Pet class to fill in the missing pieces
class Pet:
    def __init__(self, name, pet_type, food, owner):
        self.name = name
        self.type = pet_type
        self.food = food
        self.owner = owner

    def feed(self):
        print('It is time for {} to eat {}'.format(self.name, self.food))

    def greet(self):
        print('Hello, my name is {}, I am a {}, and my owner is {}'.format(self.name, self.type, self.owner))

rover = Pet("Rover", "dog", "kibble", "Mary")
princess = Pet("Princess", "cat", "tuna", "Mary")
rover.greet()
princess.greet()
rover.feed()
princess.feed()


# TODO: 1.3 create a UsedCar class
# details: year, make, model, mileage, price
class UsedCar:
    def __init__(self, year, make, model, mileage, price):
        self.year = year
        self.make = make
        self.model = model
        self.mileage = mileage
        self.price = price


# TODO: 1.4 create 3 instances of UsedCar
# 1. your car (or a friend's car, or just make one up)
my_car = UsedCar(2019, "Honda", "Civic", 58400, 17500)
# 2. 2027 Volkswagen ID.Buzz, brand new, for $60,000
id_buzz = UsedCar(2027, "Volkswagen", "ID.Buzz", 0, 60000)
# 3. a car you imagine Tom Holland would drive
tom_car = UsedCar(2024, "Audi", "RS e-tron GT", 4200, 147000)


# TODO: 1.5 create a custom class
# you decide the details; at least 3 properties and 1 function
class VideoGame:
    def __init__(self, title, genre, release_year, rating):
        self.title = title
        self.genre = genre
        self.release_year = release_year
        self.rating = rating

    def summary(self):
        print("{} ({}) - Genre: {}, Rating: {}/10".format(
            self.title, self.release_year, self.genre, self.rating
        ))


# TODO: 1.6 create 2 instances of your custom class
game1 = VideoGame("Elden Ring", "Action RPG", 2022, 9.5)
game2 = VideoGame("Hollow Knight", "Metroidvania", 2017, 9.4)
game1.summary()
game2.summary()


### PART 2 ###
# NOTE: Exercise 2.2 below asks you to make a GUESS.
#       You will NOT lose any points if you guess wrong.
#       The point is to think, analyze, and make an educated guess.

# TODO: 2.1 review the following code (just look at it, think about it)
print('twos\tthrees\tfours\tfives\tsixes\tsevens\teights\tnines\ttens')
for i in range(2, 11):
    one_line = ''
    for j in range(2, 11):
        mult = '{}x{}={}\t'.format(j, i, i*j)
        one_line += mult
    print(one_line)

# TODO: 2.2 do NOT execute the code, but do write what you think is does
# right here, in a comment:
# Prediction: It prints a header row naming the columns 'twos' through 'tens' separated by tabs,
# followed by a 9x9 multiplication table for numbers 2 through 10. Each row corresponds to a fixed
# multiplier i (2..10), and each column across the row multiplies j (2..10) by i formatted as "jx i=product"
# separated by tab characters.

# TODO: 2.3 execute the code, then write what it actually did
# right here, in a comment:
# Actual result: It printed the header line "twos  threes  fours ... tens" followed by 9 rows where
# each column is one times-table (column 1 is 2x2=4 down to 2x10=20, column 2 is 3x2=6 down to 3x10=30,
# up through column 9 which is 10x2=20 down to 10x10=100). On the final row (i=10), the entries like
# "10x10=100" are slightly wider, causing minor tab-stop alignment shift compared to shorter entries.

# TODO: 2.4 if you have any questions about the code (part 2), write them
# right here, in a comment:
# No questions — the nested loop flips the usual row-first order by formatting j before i so that each
# vertical column matches its header ("twos", "threes", ..., "tens"), and using fixed-width formatting
# (e.g. f"{j}x{i}={i*j:<3}") would keep columns aligned even when products reach 3 digits.
