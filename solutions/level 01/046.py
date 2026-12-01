# https://projecteuler.net/problem=46
# Goldbach's Other Conjecture

from math import isqrt

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False

    return True


def is_goldbach(n):
    k = 1

    while 2 * k * k < n:
        p = n - 2 * k * k

        if is_prime(p):
            return True

        k += 1

    return False


n = 9

while True:
    if not is_prime(n) and not is_goldbach(n):
        print(n)
        break

    n += 2