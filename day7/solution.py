from collections import defaultdict
from graphlib import TopologicalSorter

with open("input", "r") as f:
    instructions = f.read().splitlines()

def parse_pos(pos: str) -> tuple[int]:
    return tuple(map(int, pos.split(",")))

dep_tree = defaultdict(list)
for instruction in instructions:
    match instruction.split():
        case [a, "is", pos, "from", b]:
            dep_tree[a].append(b)
        case [a, "is", "between", b, "and", c]:
            dep_tree[a].extend([b,c])

ts = TopologicalSorter(dep_tree)
order = list(ts.static_order())
sorted_instructions = sorted(instructions, key=lambda i: order.index(i.split()[0]))

positions = {}
for instruction in sorted_instructions:
    try:
        match instruction.split():
            case [a, "is", "at", pos]:
                positions[a] = parse_pos(pos)
            case [a, "is", pos, "from", b]:
                d = parse_pos(pos)
                positions[a] = (positions[b][0] + d[0], positions[b][1] + d[1])
            case [a, "is", "between", b, "and", c]:
                pos_b = positions[b]
                pos_c = positions[c]
                vec_bc = (positions[b][0] - positions[c][0], positions[b][1] - positions[c][1])
                positions[a] = (pos_c[0] + vec_bc[0] // 2, pos_c[1] + vec_bc[1] // 2)
    except KeyError as e:
        continue

print(f"P1: {','.join(map(str, positions["SHOVEL"]))}")
print(f"P2: {','.join(map(str, positions["X"]))}")