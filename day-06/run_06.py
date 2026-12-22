import sys
import timeit
from collections import defaultdict
import numpy as np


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
    for i in range(1, len(grid)):
        for j in range(1, len(grid[0])):
            for a in network[grid[i][j - 1]]:
                if a != grid[i - 1][j - 1] and a in network[grid[i - 1][j]]:
                    grid[i].append(a)
    return grid


def solve_1(connections: list[tuple[int, list[int]]]) -> int:
    network = make_network(connections)
    grid = make_grid(network)
    return grid[len(grid) // 2][len(grid[0]) // 2]


def find_ij_by_id(grid: list[list[int]], target_idx: int) -> tuple[int, int]:
    for i, row in enumerate(grid):
        for j, idx in enumerate(row):
            if target_idx == idx:
                return i, j
    return -1, -1


def solve_2(connections: list[tuple[int, list[int]]]) -> str:
    network = make_network(connections)
    grid = make_grid(network)
    i1, j1 = find_ij_by_id(grid, 1)
    i2, j2 = find_ij_by_id(grid, 2)
    i3, j3 = find_ij_by_id(grid, 3)
    iy, jy = find_ij_by_id(grid, 2026)
    ij1 = np.array([[i1, j1]]).T
    ij2 = np.array([[i2, j2]]).T
    ij3 = np.array([[i3, j3]]).T
    ijy = np.array([[iy, jy]]).T
    x1, y1 = 47, 30
    x2, y2 = 29, 59
    x3, y3 = 56, 35
    xy1 = np.array([[x1, y1]]).T
    xy2 = np.array([[x2, y2]]).T
    xy3 = np.array([[x3, y3]]).T
    dij = np.hstack((ij2 - ij1, ij3 - ij1)).T
    dxy = np.hstack((xy2 - xy1, xy3 - xy1)).T
    # dxy = R * dij
    # xy = R * (ij - i1j1) + x1y1
    # R = dxy * dij^-1
    # R = np.linalg.matmul(dxy, np.linalg.inv(dij))
    # I'm not sure why matnul isn't working.
    R = np.rint(np.linalg.solve(dij, dxy)).astype(int)
    assert np.all(xy1 == np.linalg.matmul(R, ij1 - ij1) + xy1)
    # print(xy2, np.linalg.matmul(R, ij2 - ij1) + xy1)
    assert np.all(xy2 == np.linalg.matmul(R, ij2 - ij1) + xy1)
    assert np.all(xy3 == np.linalg.matmul(R, ij3 - ij1) + xy1)
    xyy = np.linalg.matmul(R, ijy - ij1) + xy1
    return f"{xyy[0, 0]},{xyy[1, 0]}"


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
    if "2" in argv:
        print(solve_2(connections))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
