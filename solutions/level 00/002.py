# https://projecteuler.net/problem=2
# Even Fibonacci Numbers

def fibonacci(limit):
    a, b = 1, 2
    while a <= limit:
        yield a
        a, b = b, a + b

total = sum(x for x in fibonacci(4_000_000) if x % 2 == 0)
print(total)