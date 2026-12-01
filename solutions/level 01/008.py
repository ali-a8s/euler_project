# https://projecteuler.net/problem=8
# Largest Product in a Series


path = r"C:\Users\LOQ\Code\euler\data\0008_nums_products.txt"

with open(path, 'r', encoding="utf-8") as f:
    content = f.read()

def calc_prod(line):
    ls = line.split(" ")
    ls = [int(i) for i in ls]
    result = 1

    for i in ls:
        result *= i

    return result

n = 0
max_value = 0
max_line = ""
while n + 13 <= len(content):
    line = ' '.join(content[n:n+13])   
    prod = calc_prod(line)
    if prod > max_value:
        max_value = prod
        max_line = line                        
    n += 1

print(max_line)
print(max_value)