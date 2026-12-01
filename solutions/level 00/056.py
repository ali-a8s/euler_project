# https://projecteuler.net/problem=56
# Powerful Digit Sum

def sum_of_digits(num):
    ls = [int(i) for i in str(num)]
    return sum(ls)

result = 0
for a in range(100):
    for b in range(100):
        power = sum_of_digits(a**b)
        if power > result:
            result = power

print(result)        