import math
from collections import OrderedDict
from re import match

buttons = []

with open('05.txt', 'r') as in_file:
    for l in in_file.read().strip().split(' '):
        if m := match(r'\[(\d)\]', l):
            buttons.append(lambda x, y=int(m.group(1)): x * 10 + y)
        elif m := match(r'\[\*(\d)\]', l):
            buttons.append(lambda x, y=int(m.group(1)): x * y)
        elif m := match(r'\[/(\d)\]', l):
            buttons.append(lambda x, y=int(m.group(1)): x // y)
        elif m := match(r'\[(\d)->(\d)\]', l):
            buttons.append(lambda x, y1=int(m.group(1)), y2=int(m.group(2)): 
                           sum(10 ** i * (y2 if (d := x // (10 ** i) % 10) == y1 else d)
                                for i in range(math.floor(math.log(x, 10) if x > 0 else 0) + 1)))
        elif match(r'\[oct\]', l):
            buttons.append(lambda x: 
                           sum(10 ** i * (x // (8 ** i) % 8)
                                for i in range(math.floor(math.log(x, 8) if x > 0 else 0) + 1)))
        elif match(r'\[bksp\]', l):
            buttons.append(lambda x: x // 10)

queue, found_under_3, found_over_3 = OrderedDict({0: 0}), set(), set()

while queue:
    v, dist = queue.popitem(last=False)
    if dist <= 3:
        found_under_3.add(v)
    else:
        found_over_3.add(v)
    for b in buttons:
        if (v1 := b(v)) >= 10000 or v1 in found_under_3 or v1 in found_over_3 or (v1 in queue and queue[v1] <= dist + 1):
            continue
        queue[v1] = dist + 1

print(sum_part1 := sum(found_under_3))
print(sum_part1 + sum(found_over_3))
