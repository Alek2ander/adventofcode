parts = {
    '.': {'known': False, 'connections': frozenset(), 'cost': 0},
    '#': {'known': True, 'connections': frozenset(), 'cost': 0},
    '|': {'known': True, 'connections': frozenset({(0, -1), (0, 1)}), 'cost': 2},
    '-': {'known': True, 'connections': frozenset({(-1, 0), (1, 0)}), 'cost': 3},
    'F': {'known': True, 'connections': frozenset({(0, 1), (1, 0)}), 'cost': 5},
    '7': {'known': True, 'connections': frozenset({(0, 1), (-1, 0)}), 'cost': 7},
    'L': {'known': True, 'connections': frozenset({(0, -1), (1, 0)}), 'cost': 11},
    'J': {'known': True, 'connections': frozenset({(0, -1), (-1, 0)}), 'cost': 13}
}

parts_by_connection = {part['connections']: part for part in parts.values() if part['known']}

def check_connections(grid, segments, coords, check_loop=False, half=False):
    must_connect, can_connect = set(), set()
    for offset in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not half else ((-1, 0), (0, -1)):
        if not grid[coords[1] + offset[1]][coords[0] + offset[0]]['known']: 
            can_connect.add(offset)
        elif (-offset[0], -offset[1]) in grid[coords[1] + offset[1]][coords[0] + offset[0]]['connections']:
            must_connect.add(offset)
    if len(must_connect) == 1 and check_loop:
        known_connect_coords = [tuple(x + o for x, o in zip(coords, offset)) for offset in must_connect][0]
        will_loop = set()
        for possible_offset in can_connect:
            possible_connect_coords = tuple(x + o for x, o in zip(coords, possible_offset))
            for third_offset in check_connections(grid, segments, possible_connect_coords)[0]:
                if tuple(x + o for x, o in zip(possible_connect_coords, third_offset)) in segments[known_connect_coords]:
                    will_loop.add(possible_offset)
        can_connect -= will_loop
    return must_connect, can_connect

def add_wire(grid, segments, wire, coords, half=False):
    grid[coords[1]][coords[0]] = wire
    if not wire['known'] or not wire['connections']:
        return
    connections = [tuple(x + o for x, o in zip(coords, offset)) for offset in check_connections(grid, segments, coords, half=half)[0]]
    if len(connections) == 0:
        segments[coords] = {coords}
        return
    if len(segments[connections[0]]) == 2:
        left = [x for x in segments[connections[0]] if x != connections[0]][0]
    else:
        left = connections[0]
    if len(connections) == 1:
        right = coords
    elif len(segments[connections[1]]) == 2:
        right = [x for x in segments[connections[1]] if x != connections[1]][0]
    else:
        right = connections[1]
    segments[left] = segments[right] = {left, right}

def get_cost(grid):
    return sum(grid[y][x]['cost'] * (1 + (y - 1) + (x - 1) * 1000)
        for x in range(1, len(grid[y]) - 1) for y in range(1, len(grid) - 1))

def fill_grid(grid, segments):
    unknowns, check_loop = [], False
    for y in range(1, len(grid) - 1):
        for x in range(1, len(grid[y]) - 1):
            if not grid[y][x]['known']:
                unknowns.append((x, y))
    while True:
        new_unknowns = []
        for coords in unknowns:
            must_connect, can_connect = check_connections(grid, segments, coords, check_loop)
            if len(must_connect) == 2:
                add_wire(grid, segments, parts_by_connection[frozenset(must_connect)], coords)
            elif len(must_connect | can_connect) == 2:
                add_wire(grid, segments, parts_by_connection[frozenset(must_connect | can_connect)], coords)
            else:
                new_unknowns.append(coords)
        if len(unknowns) == 0:
            yield get_cost(grid)
            break
        elif len(new_unknowns) == len(unknowns):
            yield get_cost(grid)
            check_loop = True
        elif len(unknowns) == 1:
            check_loop = False
        else:
            unknowns = new_unknowns

grid, segments = [], {}

with open('09.txt', 'r') as in_file:
    for y, line in enumerate(in_file.readlines()):
        line = line.strip()
        if not grid:
            grid.append([parts['#']] * (len(line) + 2))
        grid.append([parts['#']] * (len(line) + 2))
        for x, c in enumerate(line.strip()):
            add_wire(grid, segments, parts[c], (x + 1, y + 1), half=True)
    grid.append([parts['#']] * len(grid[0]))

cost_part1, cost_part2 = fill_grid(grid, segments)
print(cost_part1)
print(cost_part2)
