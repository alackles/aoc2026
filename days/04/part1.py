import re

with open("input.txt") as f:
    barcodes = [x.strip() for x in f.readlines()]

count = 0

for code in barcodes:
    candidates = re.split(r"[?]+", code)
    candidates = list(filter(lambda x: x.split(), candidates))
    if len(candidates) == 0:
        count += 1
    elif len(candidates) == 1 and len(set(candidates[0])) == 1:     # single letter
        count += 1
print(count)