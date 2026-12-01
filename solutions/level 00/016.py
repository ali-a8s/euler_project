# https://projecteuler.net/problem=16
# Power Digit Sum

def sum_of_digits(num):
    num_str = str(num)
    ls = [int(num_str[i]) for i in range(len(num_str))]

    return sum(ls)

print(f"for 2**15 sum of digits is: {sum_of_digits(2**15)}")
print(f"for 2**1000 sum of digits is: {sum_of_digits(2**1000)}")