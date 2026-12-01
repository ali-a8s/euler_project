# https://projecteuler.net/problem=59
# XOR Decryption

from itertools import product
from pathlib import Path

path = Path(r"C:\Users\LOQ\Code\euler\data\0059_cipher.txt")

# Read encrypted ASCII values
cipher = [int(x) for x in path.read_text().strip().split(",")]

common_words = [
    " the ", " and ", " of ", " to ",
    " in ", " is ", " that ", " was ",
    " for ", " with ", " on "
]

best_score = -1
best_key = None
best_text = None
best_sum = 0

# Try all possible three-letter lowercase keys
for key in product(range(ord("a"), ord("z") + 1), repeat=3):

    decrypted = [
        value ^ key[i % 3]
        for i, value in enumerate(cipher)
    ]

    # Check printable ASCII characters
    if not all(32 <= value <= 126 for value in decrypted):
        continue

    text = "".join(chr(value) for value in decrypted)

    # Score based on common English words
    score = sum(text.lower().count(word) for word in common_words)

    if score > best_score:
        best_score = score
        best_key = "".join(chr(c) for c in key)
        best_text = text
        best_sum = sum(decrypted)

print("Key:", best_key)
print("Decrypted text:")
print(best_text)
print("ASCII sum:", best_sum)