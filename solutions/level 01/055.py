# https://projecteuler.net/problem=55
# Lychrel Numbers


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def is_lychrel(n):
    for _ in range(50):
        reversed_n = int(str(n)[::-1])
        n += reversed_n

        if is_palindrome(n):
            return False

    return True


count = 0

for n in range(1, 10000):
    if is_lychrel(n):
        count += 1

print(count)