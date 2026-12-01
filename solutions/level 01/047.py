# https://projecteuler.net/problem=47
# Distinct Primes Factors


def count_distinct_prime_factors(n):
    count = 0
    p = 2

    while p * p <= n:
        if n % p == 0:
            count += 1

            while n % p == 0:
                n //= p

        p += 1

    if n > 1:
        count += 1

    return count


consecutive = 0
n = 2

while True:
    if count_distinct_prime_factors(n) == 4:
        consecutive += 1
    else:
        consecutive = 0

    if consecutive == 4:
        print(n - 3)
        break

    n += 1