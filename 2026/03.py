from itertools import combinations

trees = set()

with open('03.txt', 'r') as in_file:
    for y, line in enumerate(in_file):
        for x, c in enumerate(line.strip()):
            if c == '#':
                trees.add((x, y))

part1_count = part2_count = 0
for ((x1, y1), (x2, y2)) in combinations(trees, 2):
    dx, dy = x2 - x1, y2 - y1
    if (dx > 0 and dy >= 0 and (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees) \
    or (dx < 0 and dy <= 0 and (x1 + dy, y1 - dx) in trees and (x2 + dy, y2 - dx) in trees):
        part2_count += 1
        if dy == 0:
            part1_count += 1

print(part1_count)
print(part2_count)
