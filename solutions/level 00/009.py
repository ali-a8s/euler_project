# https://projecteuler.net/problem=9
# Special Pythagorean Triplet

for a in range(1, 500):          
    for b in range(a + 1, 500):  
        c = 1000 - a - b
        if b < c and a**2 + b**2 == c**2:
            print(f"a = {a}, b = {b}, c = {c}")
            print(f"abc = {a * b * c}")