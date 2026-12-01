# https://projecteuler.net/problem=39
# Integer Right Triangles

def perimeter(a, b, c):
    return a + b + c

def is_right_angle(a, b, c):
    if a**2 + b**2 == c**2:
        return True
    return False


# for p = 120
result = set()
for a in range(1, 101):
    for b in range(a, 101):
        for c in range(b, 101):
            if (is_right_angle(a, b, c)) and (perimeter(a, b, c) == 120):
                result.add((a, b, c))

print("for p = 120: \n")
print(result)


counts = {} 
for a in range(1, 1001):
    for b in range(a, 1001):
        for c in range(b, 1001):
            p = a + b + c
            if p > 1000:
                break         
            if is_right_angle(a, b, c):
                counts[p] = counts.get(p, 0) + 1

best_p = max(counts, key=counts.get)
print(best_p, counts[best_p])