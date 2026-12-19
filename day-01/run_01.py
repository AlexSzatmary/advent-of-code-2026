import sys
import timeit
from collections import Counter


def parse(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]


def solve_1(ns: list[int]) -> int:
    c = Counter(ns)
    most_common = c.most_common(3)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]


def solve_2(ns: list[int]) -> int:
    c = Counter(ns)
    most_common = c.most_common()
    return most_common[-3][0] * most_common[-2][0] * most_common[-1][0]


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    ns = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(ns))
    if "2" in argv:
        print(solve_2(ns))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
