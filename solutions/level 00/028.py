# https://projecteuler.net/problem=28
# Number Spiral Diagonals

def spiral_diagonals_sum(n):
    total = 1 
    for side in range(3, n + 1, 2):
        total += 4 * side * side - 6 * (side - 1)
    return total

print(spiral_diagonals_sum(1001))