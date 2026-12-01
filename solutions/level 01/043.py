# https://projecteuler.net/problem=43
# Sub-string Divisibility


from itertools import permutations

primes = [2, 3, 5, 7, 11, 13, 17]

total = 0

for digits in permutations("0123456789"):
    if digits[0] == "0":
        continue

    valid = True

    for i in range(7):
        number = int("".join(digits[i+1:i+4]))

        if number % primes[i] != 0:
            valid = False
            break

    if valid:
        total += int("".join(digits))

print(total)