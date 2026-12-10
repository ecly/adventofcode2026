import sys

filename = sys.argv[1] if len(sys.argv) > 1 else "test"
grid = open(filename).read().strip().split("\n")


trees = {}
for y in range(len(grid)):
    for x in range(len(grid[0])):
        if grid[y][x] == "#":
            trees[(x, y)] = True

max_x = max(x for x, _ in trees.keys())
max_y = max(y for _, y in trees.keys())
found = 0
for x0, y0 in trees:
    for x1 in range(x0 + 1, max_x+1):
        if not trees.get((x1, y0)):
            continue

        y1 = y0 + x1 - x0
        if trees.get((x0, y1)) and trees.get((x1, y1)):
            found += 1

print(found) #p1
