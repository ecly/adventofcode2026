import sys
from collections import Counter
from math import prod

filename = sys.argv[1] if len(sys.argv) > 1 else "test"
ns = list(map(int, open(filename).read().strip().split("\n")))
most_common = Counter(ns).most_common()
part1 = prod(id_ for id_, _count in most_common[:3])
print(part1)

part2 = prod(id_ for id_, _count in most_common[-3:])
print(part2)
