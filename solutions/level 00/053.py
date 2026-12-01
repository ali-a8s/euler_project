# https://projecteuler.net/problem=53
# Combinatoric Selections

def factorial(n):
    if (n == 0) or (n == 1):
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result

def comb_formula(n, r):
    return factorial(n) / (factorial(r) * factorial(n - r))

count = 0
for n in range(1, 101):
    for r in range(1, n + 1):
        if comb_formula(n, r) > 1_000_000:
            count += 1

print(count)