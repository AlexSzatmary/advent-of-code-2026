import sys
import timeit
from collections import defaultdict


def parse(lines: list[str]) -> list[tuple[int, list[int]]]:
    connections = []
    for line in lines:
        a, b = line.split("-")
        connections.append((int(a), list(map(int, b.split(",")))))
    return connections


def make_network(
    connections: list[tuple[int, list[int]]],
) -> defaultdict[int, list[int]]:
    network = defaultdict(list)
    for a, bs in connections:
        for b in bs:
            network[a].append(b)
            network[b].append(a)
    return network


def find_corner(network: defaultdict[int, list[int]]) -> int:
    return next(node for node, neighbors in network.items() if len(neighbors) == 2)


def make_top_row(network: defaultdict[int, list[int]]) -> list[int]:
    top_row = [find_corner(network)]
    top_row.append(network[top_row[0]][0])
    neighbors = network[top_row[-1]]
    while True:
        for n in neighbors:
            if n != top_row[-2] and len(network[n]) != 4:
                top_row.append(n)
                break
        neighbors = network[top_row[-1]]
        if len(neighbors) == 2:
            return top_row


def make_grid(network: defaultdict[int, list[int]]) -> list[list[int]]:
    grid = [make_top_row(network)]
    network[grid[0][0]][1]

    grid.append([network[grid[0][0]][1]])
    # We can do the [1] here to pick the down direction because we used the [0] to go
    # right in make_top_row

    neighbors = network[grid[1][0]]
    # make left edge
    while True:
        for n in neighbors:
            if n != grid[-2][0] and len(network[n]) != 4:
                grid.append([n])
                break
        neighbors = network[grid[-1][0]]
        if len(neighbors) == 2:
            break
    for i in range(1, len(grid) // 2 + 1):
        for j in range(1, len(grid[0]) // 2 + 1):
            for a in network[grid[i][j - 1]]:
                if a != grid[i - 1][j - 1] and a in network[grid[i - 1][j]]:
                    grid[i].append(a)
    return grid


def solve_1(connections: list[tuple[int, list[int]]]) -> int:
    network = make_network(connections)
    grid = make_grid(network)
    return grid[len(grid) // 2][len(grid[0]) // 2]


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    connections = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(connections))
    # if "2" in argv:
    #     print(solve_2(connections))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
