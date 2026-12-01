# https://projecteuler.net/problem=41
# Pandigital Prime

def is_pandigital(num):
    s = str(num)
    return sorted(s) == list('123456789'[:len(s)])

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

for length in range(7, 0, -1):
    digits = '987654321'[:length]
    start = int(digits)
    end = int('123456789'[:length])
    for n in range(start, end - 1, -1):
        if is_pandigital(n) and is_prime(n):
            print(n)
            raise SystemExit