# https://projecteuler.net/problem=14
# Longest Collatz Sequence

def collatz(num):
    count = 1

    while num > 1:
        if num % 2 == 0:
            num = num / 2
            count += 1
        else:
            num = num * 3 + 1
            count += 1

    return count

max_count = 0
max_number = 0
for i in range(2, 1_000_000):
    result = collatz(i)
    if result > max_count:
        max_count = result
        max_number = i

print(f"for {max_number} is {max_count}")