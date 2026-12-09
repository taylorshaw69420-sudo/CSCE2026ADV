# Lab 01: Advanced FIZZBUZZ using a while loop

fizz_count = 0
fizz_sum = 0
buzz_count = 0
buzz_sum = 0
fizzbuzz_count = 0
fizzbuzz_sum = 0
other_count = 0

num = 1
while num <= 100:
    if num % 3 == 0 and num % 5 == 0:
        fizzbuzz_count += 1
        fizzbuzz_sum += num
    elif num % 3 == 0:
        fizz_count += 1
        fizz_sum += num
    elif num % 5 == 0:
        buzz_count += 1
        buzz_sum += num
    else:
        other_count += 1
    num += 1

print("There were {} elements that matched the FIZZ case.".format(fizz_count))
print("The sum of those {} FIZZ elements is: {}".format(fizz_count, fizz_sum))
print("There were {} elements that matched the BUZZ case.".format(buzz_count))
print("The sum of those {} BUZZ elements is: {}".format(buzz_count, buzz_sum))
print("There were {} elements that matched the FIZZBUZZ case.".format(fizzbuzz_count))
print("The sum of those {} FIZZBUZZ elements is: {}".format(fizzbuzz_count, fizzbuzz_sum))
print("There were {} elements that matched none of those cases.".format(other_count))
