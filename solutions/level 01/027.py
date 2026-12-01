# https://projecteuler.net/problem=27
# Quadratic Primes


def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


best_count = 0
best_a = 0
best_b = 0

for b in range(2, 1001):
    if not is_prime(b):
        continue

    for a in range(-999, 1000):
        n = 0

        while True:
            result = n**2 + a*n + b

            if not is_prime(result):
                break

            n += 1

        if n > best_count:
            best_count = n
            best_a = a
            best_b = b

print("a =", best_a)
print("b =", best_b)
print("consecutive primes =", best_count)
print("a * b =", best_a * best_b)