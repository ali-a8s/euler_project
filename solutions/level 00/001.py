# https://projecteuler.net/problem=1
# Multiples of 3 or 5

def solve(below):
    total = 0

    for i in range(1, below):
        if (i % 3 == 0) or (i % 5 == 0):
            total += i

    return total

print(f"below 10: {solve(10)}")
print(f"below 1000: {solve(1000)}")