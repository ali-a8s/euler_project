# https://projecteuler.net/problem=10
# Summation of Primes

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

def sum_primes(n):
    result = 0

    for i in range(n):
        if is_prime(i):
            result += i

    return result

print(sum_primes(10))
print(sum_primes(2_000_000))