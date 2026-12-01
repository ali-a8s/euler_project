# https://projecteuler.net/problem=4
# Largest Palindrome Product

def is_palindromic(num):
    if int(str(num)[::-1]) == num:
        return True
    return False

max_pali = 0
for i in range(100, 1000):
    for j in range(100, 1000):
        prod = i * j
        if is_palindromic(prod):
            if prod > max_pali:
                max_pali = prod

print(max_pali)