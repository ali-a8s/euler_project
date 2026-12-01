# https://projecteuler.net/problem=37
# Truncatable Primes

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

def is_truncatable(num):
    if num < 10:
        return False
    if not is_prime(num):
        return False

    # right to left 
    temp = num
    while temp > 0:
        if not is_prime(temp):
            return False
        temp //= 10

    # left to right
    divisor = 10 ** (len(str(num)) - 1)
    temp = num
    while divisor > 1:
        temp = num % divisor
        if not is_prime(temp):
            return False
        divisor //= 10

    return True

result = []
total = []
n = 11
while len(result) < 11:
    if is_truncatable(n):
        result.append(n)
    n += 1

print(result)
print(sum(result))