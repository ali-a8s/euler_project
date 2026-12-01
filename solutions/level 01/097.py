# https://projecteuler.net/problem=97
# Large Non-Mersenne Prime

number = (28433 * pow(2, 7830457, 10**10) + 1) % 10**10

print(number)