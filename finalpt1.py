fizz_sum = 0
buzz_sum = 0
fizzbuzz_sum = 0

for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        fizzbuzz_sum += n
    elif n % 3 == 0:
        fizz_sum += n
    elif n % 5 == 0:
        buzz_sum += n

print(f"The sum of all FIZZ numbers is {fizz_sum}\n")
print(f"The sum of all BUZZ numbers is {buzz_sum}\n")
print(f"The sum of all FIZZBUZZ numbers is {fizzbuzz_sum}")