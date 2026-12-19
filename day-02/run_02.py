import sys
import timeit
from collections import Counter


def parse(lines: list[str]) -> str:
    return lines[0][:-1]


def solve_1(program: str) -> int:
    c_to_i = {c: i for (i, c) in enumerate("roygbv")}
    here = "r"
    distance = 0
    for c in program:
        if c == here:
            distance += 6
        else:
            distance += (c_to_i[c] - c_to_i[here]) % 6
        here = c
    return distance


def solve_2(program: str) -> int:
    c_to_i = {c: i for (i, c) in enumerate("roygbv")}
    letters = Counter(program)
    here = "r"
    distance = 0
    if "r" in letters:
        distance += 6
    for c in "rvbgyo":
        if c in letters:
            distance += (c_to_i[c] - c_to_i[here]) % 6
            distance += 6 * (letters[c] - 1)
            here = c
    return distance


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    program = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(program))
    if "2" in argv:
        print(solve_2(program))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
