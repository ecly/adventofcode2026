import sys
from collections import Counter

filename = sys.argv[1] if len(sys.argv) > 1 else "test"
program = open(filename).read().strip()
order = "roygbv"
o = {c: i for i, c in enumerate(order)}


def dist_for_program(program) -> int:
    pos = 0
    traveled = 0
    for c in program:
        new_pos = o[c]
        dist = (new_pos - pos) % len(order) or len(order)
        pos = new_pos
        traveled += dist

    return traveled


def longest_program(program):
    counts = Counter(program)
    best_order = "rvbgyo"
    longest_program = []
    for c in best_order:
        longest_program.extend([c] * counts[c])

    return "".join(longest_program)


print(dist_for_program(program))
print(dist_for_program(longest_program(program)))
