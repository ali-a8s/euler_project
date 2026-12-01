# https://projecteuler.net/problem=32
# Pandigital Products

def is_pandigital(num):
    s = str(num)
    return sorted(s) == list('123456789'[:len(s)])

products = set()

# len(a) = 1 / len(b) = 4 / len(c) = 4
for a in range(1, 10):
    for b in range(1000, 10_000):
        c = a * b
        num = str(a) + str(b) + str(c)

        if is_pandigital(num):
            products.add(c)

# len(a) = 2 / len(b) = 3 / len(c) = 4
for a in range(10, 100):
    for b in range(100, 1000):
        c = a * b
        num = str(a) + str(b) + str(c)

        if is_pandigital(num):
            products.add(c)

print(sum(products))