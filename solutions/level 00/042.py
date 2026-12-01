# https://projecteuler.net/problem=42
# Coded Triangle Numbers

import math 

def calculate_word_value(word):
    letter_values = {
    'A': 1,  'B': 2,  'C': 3,  'D': 4,  'E': 5,  'F': 6,  'G': 7,
    'H': 8,  'I': 9,  'J': 10, 'K': 11, 'L': 12, 'M': 13, 'N': 14,
    'O': 15, 'P': 16, 'Q': 17, 'R': 18, 'S': 19, 'T': 20, 'U': 21,
    'V': 22, 'W': 23, 'X': 24, 'Y': 25, 'Z': 26
    }

    total = 0
    for chr in word.upper():
        total += letter_values[chr]

    return total

def is_triangle(num):
    if num < 1:
        return False

    d = 1 + 8 * num
    s = math.isqrt(d)
    return s * s == d

path = r"C:\Users\LOQ\Code\euler\data\0042_words.txt"

with open(path, 'r', encoding="utf-8") as f:
    content = f.read()

words = [w.strip('"') for w in content.split(",")]

count = 0
for word in words:
    word_value = calculate_word_value(word)
    if is_triangle(word_value):
        count += 1

print(f'there is {count} triangle words')