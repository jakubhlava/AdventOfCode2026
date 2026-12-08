from math import ceil, sqrt

with open("input", "r") as f:
    content = [ln.split()[-1] for ln in f.read().splitlines()]
    seed, start, length = content[0], int(content[1]), int(content[2])

buffer = seed
step = 1
while len(buffer) < start + length:
    buffer += "".join(buffer[step-1:step+step-1][::-1])
    step += 1

print("P1:", buffer[start-1:start-1+length])

start += 100000000000000
target = start + length
# how many steps do we need to have sum of triangular number series just before the new start?
min_steps = ceil((sqrt(1 + 8 * (target - len(seed))) - 1) / 2) - 1

final_section_start = len(seed) + (min_steps*(min_steps + 1))//2
final_section_end = len(seed) + ((min_steps+1)*(min_steps + 2))//2
big_buffer_offset = start - final_section_start

buffer = seed
step = 1
while len(buffer) < (min_steps + 1) * 2:
    buffer += "".join(buffer[step-1:step+step-1][::-1])
    step += 1

final_section = "".join(buffer[min_steps:min_steps+min_steps+2][::-1])

print("P2:", final_section[big_buffer_offset:big_buffer_offset+length])
