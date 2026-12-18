import sys
from collections import defaultdict


def bfs_max_dist(graph: dict[str, set[str]], source: str) -> int:
    dist = 0
    nbs = {source}
    seen = {source}
    while nbs:
        dist += 1
        next_nbs = set()
        for n in nbs:
            for nb in graph[n]:
                if nb in seen:
                    continue

                seen.add(nb)
                next_nbs.add(nb)

        nbs = next_nbs

    return dist


def p1(graph: dict[str, set[str]]) -> str:
    max_dists = [(bfs_max_dist(graph, c), c) for c in graph]
    return sorted(max_dists)[0][1]


def p2(graph: dict[str, set[str]]) -> str:
    _coords = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    return "TODO"


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "test"
    graph = defaultdict(set)
    lines = open(filename).read().strip().split("\n")
    for line in lines:
        light, conns = line.split("-")
        nbs = conns.split(",")
        graph[light].update(nbs)
        for nb in nbs:
            graph[nb].add(light)

    graph = dict(graph)
    print(p1(graph))
    print(p2(graph))


main()
