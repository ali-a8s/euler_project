# https://projecteuler.net/problem=40
# Champernowne's Constant

parts = []
count = 1

while count < 1_000_001:
    parts.append(str(count))
    count += 1

number = ''.join(parts)

positions = [1, 10, 100, 1000, 10000, 100000, 1000000]

result = 1

for pos in positions:
    result *= int(number[pos - 1])

print(result)