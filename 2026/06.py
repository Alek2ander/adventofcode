import itertools
import math

graph = {}

with open('06.txt', 'r') as in_file:
    for line in in_file.readlines():
        id, connections = line.strip().split('-')
        if id not in graph:
            graph[id] = set()
        for c in connections.split(','):
            if c not in graph:
                graph[c] = set()
            graph[id].add(c)
            graph[c].add(id)

start_corner, perimeter = '', 0
for id, connections in graph.items():
    if len(connections) < 4:
        perimeter += 1
    if len(connections) == 2 and not start_corner:
        start_corner = id

width = math.floor((p := (perimeter + 4) // 2) + math.sqrt(p ** 2 - 4 * len(graph))) // 2
height = p - width
grid, coords = [[''] * width for _ in range(height)], {k: (-1, -1) for k in ('1', '2', '3', '2026')}

for j in range(height):
    for i in range(width):
        if i == 0 and j == 0:
            grid[j][i] = start_corner
        elif j == 0:
            grid[j][i] = next(c for c in graph[grid[j][i - 1]] if len(graph[c]) < 4 and (i == 1 or c != grid[j][i - 2]))
        elif i == 0:
            grid[j][i] = next(c for c in graph[grid[j - 1][i]] if len(graph[c]) < 4 and (c != (grid[j - 2][i] if j > 1 else grid[j - 1][i + 1])))
        else:
            grid[j][i] = next(c for c in graph[grid[j][i - 1]] & graph[grid[j - 1][i]] if c != grid[j - 1][i - 1])
        if grid[j][i] in coords:
            coords[grid[j][i]] = (i, j)

print(grid[height // 2][width // 2])

targets = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}

for dx, dy, flip in itertools.product((-1, 1), (-1, 1), (0, 1)): 
    x0, y0 = targets['1'][0] - dx * coords['1'][0 + flip], targets['1'][1] - dy * coords['1'][1 - flip]
    if x0 + dx * coords['2'][0 + flip] == targets['2'][0] and y0 + dy * coords['2'][1 - flip] == targets['2'][1] \
    and x0 + dx * coords['3'][0 + flip] == targets['3'][0] and y0 + dy * coords['3'][1 - flip] == targets['3'][1]:
        print(f'{x0 + dx * coords['2026'][0 + flip]},{y0 + dy * coords['2026'][1 - flip]}')
        break
