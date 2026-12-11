import sys
from itertools import cycle, product

filename = sys.argv[1] if len(sys.argv) > 1 else "test"
barcodes = open(filename).read().strip().split("\n")


def test_if_resolves(barcode: str, instructions: str) -> bool:
    rem = barcode
    for c in cycle(instructions):
        if not rem:
            return True
        if rem[0] in (c, "?"):
            rem = rem[1:]
            continue

        return False

    return False  # shouldn't happen


def fewest_instructions_naive(barcode: str) -> int:
    min_instructions = len(set(barcode.replace("?", "")))
    # we know the barcodes are not very long, so let's not be smarter than necessary
    for length in range(min_instructions, len(barcode)):
        for instruction in product(["r", "o", "y", "g", "b", "v"], repeat=length):
            if test_if_resolves(barcode, "".join(instruction)):
                return length

    return len(barcode)


p1 = sum(fewest_instructions_naive(bc) for bc in barcodes)
print(p1)
