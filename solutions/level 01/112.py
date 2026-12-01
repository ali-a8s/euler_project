# https://projecteuler.net/problem=112
# Bouncy Numbers


def is_bouncy(n):
    digits = str(n)

    increasing = False
    decreasing = False

    for i in range(len(digits) - 1):
        if digits[i] < digits[i + 1]:
            increasing = True
        elif digits[i] > digits[i + 1]:
            decreasing = True

        if increasing and decreasing:
            return True

    return False


bouncy_count = 0
n = 1

while True:
    if is_bouncy(n):
        bouncy_count += 1

    if bouncy_count * 100 == n * 99:
        print(n)
        break

    n += 1