# https://projecteuler.net/problem=25
# 1000-digit Fibonacci Number

def fibonacci_gen():
    a, b = 1, 1
    while True:
        yield a
        a, b = b, a + b

gen = fibonacci_gen()
index = 1
for num in gen:
    if len(str(num)) >= 1000:
        print("number: ", num)
        print("index: ", index)
        break
    index += 1