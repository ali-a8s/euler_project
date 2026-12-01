# https://projecteuler.net/problem=63
# Powerful Digit Counts

import math

count = 0

for a in range(1, 10):
    if a == 1:
        count += 1
        continue

    max_n = int(1 / (1 - math.log10(a)))

    for n in range(1, max_n + 1):
        if len(str(a ** n)) == n:
            count += 1

print(count)
