# https://projecteuler.net/problem=33
# Digit Cancelling Fractions

from fractions import Fraction
from math import gcd

def is_digit_cancelling(num, den):
    if num >= den:
        return False

    n1, n2 = num // 10, num % 10   
    d1, d2 = den // 10, den % 10   

    if n2 == d1 and n2 != 0:
        if d2 != 0 and num * d2 == den * n1:
            if n2 != 0:
                return True

    if n1 == d2 and n1 != 0:
        if d1 != 0 and num * d1 == den * n2:
            if n1 != 0:
                return True

    if n1 == d1 and n1 != 0:
        if d2 != 0 and num * d2 == den * n2:
            if n1 != 0:
                return True

    if n2 == d2 and n2 != 0:
        if d1 != 0 and num * d1 == den * n1:
            if n2 != 0:
                return True

    return False


def main():
    fractions = []

    for num in range(10, 100):
        for den in range(num + 1, 100):  
            if is_digit_cancelling(num, den):
                fractions.append((num, den))

    print("fractions: ", fractions)

    product = Fraction(1, 1)
    for num, den in fractions:
        product *= Fraction(num, den)

    print("pruducts: ", product)

if __name__ == "__main__":
    main()