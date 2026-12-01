# https://projecteuler.net/problem=49
# Prime Permutations


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

primes = [n for n in range(1001, 10000, 2) if is_prime(n)]


groups = {}

for n in primes:
    key = ''.join(sorted(str(n)))
    groups.setdefault(key, []).append(n)


for group in groups.values():
    if len(group) < 3:
        continue

    for i in range(len(group)):
        for j in range(i + 1, len(group)):
            a = group[i]
            b = group[j]
            c = 2 * b - a

            if c in group:
                if a == 1487:
                    continue

                print(a, b, c)
                print(str(a) + str(b) + str(c))