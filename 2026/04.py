with open('04.txt', 'r') as in_file:
    lines = tuple(line.strip() for line in in_file.readlines())

def min_instructions(s):
    for i in range(1, len(s)):
        instructions = [c for c in s[:i]]
        for j, c in enumerate(s[i:], i):
            if c == '?':
                continue
            elif instructions[j % i] == '?':
                instructions[j % i] = c
            elif instructions[j % i] != c:
                break
        else:
            return i
    return len(s)

print(sum(map(min_instructions, lines)))
print(min_instructions(''.join(lines)))
