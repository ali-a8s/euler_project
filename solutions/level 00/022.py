# https://projecteuler.net/problem=22
# Names Scores

LETTER_VALUES = {
    'A': 1,  'B': 2,  'C': 3,  'D': 4,  'E': 5,  'F': 6,  'G': 7,
    'H': 8,  'I': 9,  'J': 10, 'K': 11, 'L': 12, 'M': 13, 'N': 14,
    'O': 15, 'P': 16, 'Q': 17, 'R': 18, 'S': 19, 'T': 20, 'U': 21,
    'V': 22, 'W': 23, 'X': 24, 'Y': 25, 'Z': 26
}

def calculate_value(word):
    return sum(LETTER_VALUES[ch] for ch in word.upper())

path = r"C:\Users\LOQ\Code\euler\data\0022_names.txt"

with open(path, 'r', encoding="utf-8") as f:
    content = f.read()

names = [w.strip('"') for w in content.split(",")]
names.sort()                           

total = 0
for i, name in enumerate(names, start=1):
    total += i * calculate_value(name)

print(total)