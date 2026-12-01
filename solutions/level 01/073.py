# https://projecteuler.net/problem=73
# Counting Fractions in a Range

from math import gcd

count = 0

for d in range(2, 12001):
    start = d // 3 + 1
    end = (d - 1) // 2

    for n in range(start, end + 1):
        if gcd(n, d) == 1:
            count += 1

print(count)
