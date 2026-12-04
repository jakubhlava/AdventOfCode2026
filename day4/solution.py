from itertools import batched

with open("input", "r") as f:
    barcodes = f.read().splitlines()

def solve_normal_barcode(barcode):
    for i in range(1, len(barcode) + 1):
        batches = list(batched(barcode, n=i))
        ok = True
        for j in range(i):
            spotted = set()
            for batch in batches:
                if j < len(batch):
                    spotted.add(batch[j])
            if not (("?" in spotted and len(spotted) <= 2) or ("?" not in spotted and len(spotted) == 1)):
                ok = False
                break
        if ok:
            return i
    return len(barcode)

total_instructions = 0
for barcode in barcodes:
    total_instructions += solve_normal_barcode(barcode)

print("P1:", total_instructions)
print("P2:", solve_normal_barcode("".join(barcodes)))