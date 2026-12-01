# https://projecteuler.net/problem=21
# Amicable Numbers

def sum_factors(num):
    return sum(i for i in range(1, num) if num % i == 0)

divisors_sum = {}

for i in range(1, 10000):
    divisors_sum[i] = sum_factors(i)

total = 0

for i in range(1, 10000):
    j = divisors_sum[i]

    if j != i and j in divisors_sum:
        if divisors_sum[j] == i:
            total += i

print(total)
