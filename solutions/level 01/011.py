# https://projecteuler.net/problem=11
# Largest Product in a Grid


path = r"C:\Users\LOQ\Code\euler\data\0011_grid.txt"

with open(path, "r") as f:
    grid = [[int(n) for n in line.split()] for line in f]

rows = len(grid)
cols = len(grid[0])

directions = [
    (0, 1),   # Horizontal
    (1, 0),   # Vertical
    (1, 1),   # Diagonal right
    (1, -1)   # Diagonal left
]

max_product = 0
best_numbers = []

for i in range(rows):
    for j in range(cols):

        for di, dj in directions:
            numbers = []

            for k in range(4):
                r = i + k * di
                c = j + k * dj

                if not (0 <= r < rows and 0 <= c < cols):
                    break

                numbers.append(grid[r][c])

            if len(numbers) == 4:
                product = 1

                for n in numbers:
                    product *= n

                if product > max_product:
                    max_product = product
                    best_numbers = numbers

print("Numbers:", best_numbers)
print("Maximum product:", max_product)