# https://projecteuler.net/problem=13
# Large Sum

path = r"C:\Users\LOQ\Code\euler\data\0013_nums.txt"

with open(path, 'r', encoding="utf-8") as f:
    content = f.read()

ls = list(map(int, content.split("\n")))

total = sum(ls)
print(str(total)[:10])