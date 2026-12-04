from collections import Counter
from math import prod

with open("input.txt", "r", encoding="utf-8") as f:
    counts = Counter(line.strip() for line in f if line.strip())

bottom = counts.most_common()

least3_ids = [int(id_) for id_, _ in bottom[-3:]]
print("The top 3 ids are:", least3_ids)
print("Answer:", prod(least3_ids))