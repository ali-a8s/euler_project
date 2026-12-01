# https://projecteuler.net/problem=45
# Triangular, Pentagonal, and Hexagonal

import math

def is_pentagonal(x):
    d = 1 + 24 * x
    s = math.isqrt(d)
    return s * s == d and (1 + s) % 6 == 0

def is_hexagonal(x):
    d = 1 + 8 * x
    s = math.isqrt(d)
    return s * s == d and (1 + s) % 4 == 0

def solve():
    n = 144
    while True:
        h = n * (2 * n - 1)
        if is_pentagonal(h):
            return h, n
        n += 1

if __name__ == "__main__":
    result, n = solve()
    print(f"result: {result}")