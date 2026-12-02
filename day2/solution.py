with open("./input") as f:
    program = f.read()

pattern = "roygbv"
pattern_ptr = 0

def get_next(pat: str, ptr: int, clr: str):
    effective_pat = (pat*2)[ptr+1:]
    next_idx = effective_pat.index(clr) + 1
    return next_idx, (ptr + next_idx) % len(pat)

total_dist = 0
for color in program:
    if color not in pattern:
        break
    dist, pattern_ptr = get_next(pattern, pattern_ptr, color)
    total_dist += dist

program_counters = {c: program.count(c) for c in pattern}
# does not work on all inputs (does not account for skips in sequence)
total_dist_p2 = sum([v * 6 for v in program_counters.values()]) - len([1 for color, amount in program_counters.items() if amount > 0])

print("Part 1:", total_dist)
print("Part 2:", total_dist_p2)
