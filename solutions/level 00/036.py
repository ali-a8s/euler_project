# https://projecteuler.net/problem=36
# Double-base Palindromes

def is_palindromic(num):
    if int(str(num)[::-1]) == num:
        return True
    return False

total = 0
for i in range(1_000_000):
    base_2 = int(bin(i)[2:])

    if is_palindromic(i) and is_palindromic(base_2):
        print(f"{i} = {base_2}")
        total += i


print(f"total is: {total}")