def fibonacci(limit):
    a, b = 1, 1
    while a <= limit:
        yield a
        a, b = b, a + b