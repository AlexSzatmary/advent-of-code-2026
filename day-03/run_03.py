import sys
import timeit


def parse(lines: list[str]) -> list[str]:
    return [line[:-1] for line in lines if line]


def solve_1(forest: list[str]) -> int:
    n_trees = 0
    for i in range(len(forest) - 1):
        for j in range(len(forest[0]) - 1):
            if forest[i][j] == "#":
                for delta in range(1, min(len(forest) - i, len(forest[0]) - j)):
                    if (
                        forest[i][j + delta] == "#"
                        and forest[i + delta][j] == "#"
                        and forest[i + delta][j + delta] == "#"
                    ):
                        n_trees += 1
    return n_trees


def solve_2(forest: list[str]) -> int:
    n_trees = 0
    imax = len(forest)
    jmax = len(forest[0])
    for i in range(len(forest) - 1):
        for j in range(len(forest[0]) - 1):
            if forest[i][j] == "#":
                for dx in range(0, imax - i):
                    for dy in range(1, jmax - j):
                        if (
                            (i + dy < imax and j - dx >= 0)
                            and (i + dx + dy) < imax
                            and (j + dy - dx) < jmax
                        ):
                            if (
                                forest[i + dx][j + dy] == "#"
                                and forest[i + dy][j - dx] == "#"
                                and forest[i + dx + dy][j + dy - dx] == "#"
                            ):
                                n_trees += 1
    return n_trees


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    forest = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(forest))
    if "2" in argv:
        print(solve_2(forest))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
