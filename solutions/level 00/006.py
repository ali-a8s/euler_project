# https://projecteuler.net/problem=6
# Sum Square Difference
# sum of the squares: 1**2 + 2**2 + 3**2 ...
# square of the sum (1 + 2 + 3 ...) ** 2

def sum_of_square(n):
    ls = [i**2 for i in range(1, n + 1)]
    return sum(ls)

def square_of_sum(n):
    ls = [i for i in range(1, n + 1)]
    return sum(ls) ** 2

def solve(n):
    return square_of_sum(n) - sum_of_square(n)

print(f"for first 10 natural numbers: {solve(10)}")
print(f"for first 100 natural numbers: {solve(100)}")