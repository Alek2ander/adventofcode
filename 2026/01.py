from collections import Counter
from math import prod

with open('01.txt', 'r') as in_file:
    parts = tuple(v[0] for v in Counter(map(int, in_file.readlines())).most_common())

print(prod(parts[:3]))
print(prod(parts[-3:]))
