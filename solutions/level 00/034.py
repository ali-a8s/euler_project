# https://projecteuler.net/problem=34
# Digit Factorials

def factorial(n):
    if (n == 0) or (n == 1):
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result

def is_curious(num):
    ls = [int(i) for i in str(num)]

    total = 0
    for i in ls:
        total += factorial(i)

    if num == total:
        return True
    return False

top = 7 * factorial(9)
total = 0

for i in range(2, top):
    if is_curious(i):
        total += i

print(total)