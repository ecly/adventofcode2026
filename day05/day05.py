import sys
from collections import deque
from itertools import product

filename = sys.argv[1] if len(sys.argv) > 1 else "test"
input_ = open(filename).read().strip().split()


def push_button(button: str, value: int = 0) -> int:
    b = button.strip("[]")
    if b == "bksp":
        return int(str(value)[:-1] or "0")
    elif b == "oct":
        return int(oct(value)[2:])
    elif "->" in b:
        a, b = b.split("->")
        return int(str(value).replace(a, b))
    elif b.isdigit():
        return int(str(value) + b)

    return int(eval(str(value) + b))


def p1():
    results = []
    for bs in product(input_, repeat=3):
        result = 0
        for b in bs:
            result = push_button(b, result)
        results.append((result, bs))

    return sum(set(r for r, _ in results))


def p2():
    seen = set()
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for b in input_:
            nv = push_button(b, v)
            if nv in seen:
                continue
            if len(str(nv)) > 4:
                continue
            seen.add(nv)
            queue.append(nv)

    return sum(seen)


print(p1())
print(p2())
