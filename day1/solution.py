from functools import reduce
from operator import mul

with open("input", "r") as f:
    ids = [int(x) for x in f.readlines()]
    
counts = {x: ids.count(x) for x in ids}

p1 = reduce(mul, map(lambda x: x[0], sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]))
p2 = reduce(mul, map(lambda x: x[0], sorted(counts.items(), key=lambda x: x[1])[:3]))

print("P1:", p1)
print("P2:", p2)