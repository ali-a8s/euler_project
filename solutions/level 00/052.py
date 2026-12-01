# https://projecteuler.net/problem=52
# Permuted Multiples

def same_digits(a, b):
    return sorted(str(a)) == sorted(str(b))

x = 1
while True:
    digits = sorted(str(x))

    if all(digits == sorted(str(x * i)) for i in range(2, 7)):
        print(x)
        break

    x += 1
