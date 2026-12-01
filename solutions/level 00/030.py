# https://projecteuler.net/problem=30
# Digit Fifth Powers

def sum_of_pow(num):
    num_str = str(num)
    ls = [int(num_str[i]) for i in range(len(num_str))]

    result = 0
    for i in ls:
        result += i**5

    return result

total = 0
for i in range(2, 300_000):
    if i == sum_of_pow(i):
        print(i)
        total += i

print(f"total is {total}")