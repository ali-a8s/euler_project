# https://projecteuler.net/problem=35
# Circular Primes

from itertools import permutations

def is_prime(num):
    if num <= 1:
        return False
    else:
        prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                prime = False
                return prime
            
        return prime

def rotations(num):
    s = str(num)
    return [int(s[i:] + s[:i]) for i in range(len(s))]

def is_circula_prime(num):
    ls = rotations(num)

    for i in ls:
        if not is_prime(i):
            return False

    return True

def calc_circula_primes(num):
    result = []

    for i in range(num):
        if is_circula_prime(i):
            result.append(i)

    return result

under_100 = calc_circula_primes(100)
under_milion = calc_circula_primes(1_000_000)

print(f"there is {len(under_100)} circula prime numbers under 100 are: {under_100}")
print(f"there is {len(under_milion)} circula prime numbers under 1 milion are: {under_milion}")