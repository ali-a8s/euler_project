# https://projecteuler.net/problem=92
# Square Digit Chains

def sum_of_square(num):
    ls = [int(str(num)[i]) ** 2 for i in range(len(str(num)))]
    return sum(ls)

count = 0

for i in range(1, 10_000_000):
    current = i 

    while current != 1 and current != 89:
        current = sum_of_square(current)

    if current == 89:
        count += 1

print(count)