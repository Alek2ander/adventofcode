from collections import Counter

colors = 'roygbv'
color_pair_dists = {c1 + c2: v2 - v1 + (len(colors) if v2 <= v1 else 0) for v1, c1 in enumerate(colors) for v2, c2 in enumerate(colors)}

with open('02.txt', 'r') as in_file:
    in_string = in_file.read().strip()
    part1_program = colors[0] + in_string
    part2_counter = Counter(in_string)

print(sum(color_pair_dists[part1_program[i:i + 2]] for i in range(len(part1_program) - 1)))

part2_dist, prev_c = 0, colors[0]
for c in colors[0] + colors[:0:-1]:
    if part2_counter[c] == 0:
        continue 
    part2_dist += color_pair_dists[prev_c + c] + (part2_counter[c] - 1) * color_pair_dists[c + c]
    prev_c = c
print(part2_dist)
