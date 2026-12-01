# https://projecteuler.net/problem=38
# Pandigital Multiples


largest = 0

for num in range(1, 10000):
    result = ""
    multiplier = 1

    while len(result) < 9:
        result += str(num * multiplier)
        multiplier += 1

    if len(result) == 9 and set(result) == set("123456789"):
        largest = max(largest, int(result))

print(largest)