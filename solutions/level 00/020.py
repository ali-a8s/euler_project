# https://projecteuler.net/problem=20
# Factorial Digit Sum

def factorial(n):
    if (n == 0) or (n == 1):
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result

def sum_of_digits(n):
    n_str = str(n)
    ls = [int(n_str[i]) for i in range(len(n_str))]
    return sum(ls)

def solve(n):
    n_fact = factorial(n)
    return sum_of_digits(n_fact)

print(f"for 10! = {solve(10)}")
print(f"for 100! = {solve(100)}")