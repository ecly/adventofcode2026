import sys
from functools import lru_cache


def find(locations: dict[str, str], target: str) -> tuple[int, int]:
    @lru_cache
    def _extrapolate(t: str) -> tuple[int, int]:
        relatives = []
        for c, loc in locations.items():
            if loc.endswith(t):
                relatives.append(c)

    @lru_cache
    def _find(t: str) -> tuple[int, int]:
        if t not in locations:
            return _extrapolate(t)

        loc = locations[t]
        if "is at" in loc:
            _, pos = loc.split(" is at ")
            x, y = map(int, pos.split(","))
            return x, y
        if "is between" in loc:
            _, rem = loc.split(" is between ")
            b1, b2 = rem.split(" and ")
            b1x, b1y = _find(b1)
            b2x, b2y = _find(b2)
            return ((b1x + b2x) // 2, (b1y + b2y) // 2)
        else:
            assert "from" in loc
            _, rem = loc.split(" is ")
            delta, relative_to = rem.split(" from ")
            dx, dy = map(int, delta.split(","))
            x, y = _find(relative_to)
            return x + dx, y + dy

    return _find(target)


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "test"
    lines = open(filename).read().strip().split("\n")
    locations: dict[str, str] = {}
    for line in lines:
        location, _ = line.strip().split(maxsplit=1)
        locations[location] = line

    p1 = find(locations, "SHOVEL")
    print(",".join(map(str, p1)))
    # p2 = find(locations, "X")
    # print(",".join(map(str, p2)))


main()
