# https://projecteuler.net/problem=12
# Highly Divisible Triangular Number

def count_divisors(n):
    count = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            count += 1 if i * i == n else 2
        i += 1
    return count


n = 1
triangle = 1
while count_divisors(triangle) <= 500:
    n += 1
    triangle += n

print(triangle)