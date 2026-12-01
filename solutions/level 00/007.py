# https://projecteuler.net/problem=7
# 10_001st Prime

def is_prime(num):
    if num <= 1:
        return False
    else:
        prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                prime = False
                return prime
            
        return prime

def solve(n):
    number = 1
    ls = []
    while len(ls) < n:
        if is_prime(number):
            ls.append(number)
        number += 1
    return ls[-1]


print(f"6th prime number is: {solve(6)}")
print(f"10 001th prime number is: {solve(10_001)}")