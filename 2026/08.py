import re
import math

with open('08.txt', 'r') as in_file:
    m = re.match(r'Seed: (\w+)\nPassword start: (\d+)\nPassword length: (\d+)', in_file.read())
    if m is None:
        raise ValueError('Bad input format')
    seed, start, length = m.group(1), int(m.group(2)), int(m.group(3))

def symbol_at_pos(x):
    if x < len(seed) + 1:
        return seed[x - 1]
    step = math.ceil((math.sqrt(1 + 8 * (x - len(seed))) - 1) / 2)
    return symbol_at_pos(step + ((step + 1) * step) // 2 - x + len(seed))

print(''.join(symbol_at_pos(x) for x in range(start, start + length)))
print(''.join(symbol_at_pos(x) for x in range(start + 100000000000000, start + length + 100000000000000)))
