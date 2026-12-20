import sys
import timeit


def parse(lines: list[str]) -> list[str]:
    return lines[0].split()


def microwave_oct(n: int) -> int:
    return int(oct(n)[2:])


def microwave_bksp(n: int) -> int:
    return n // 10


def make_functions(buttons: list[str]) -> list:
    functions = []
    for button in buttons:
        if button == "[oct]":
            functions.append(microwave_oct)
        elif button == "[bksp]":
            functions.append(microwave_bksp)
        elif len(button) == 3:  # [A]
            digit = int(button[1])
            functions.append(lambda i, digit=digit: i * 10 + digit)
        elif button[1] == "*":
            digit = int(button[2])
            functions.append(lambda i, digit=digit: i * digit)
        elif button[1] == "/":
            digit = int(button[2])
            functions.append(lambda i, digit=digit: i // digit)
        elif button[2:4] == "->":
            a = button[1]
            b = button[4]
            functions.append(lambda i, a=a, b=b: int(str(i).replace(a, b)))
    return functions


def find_all_numbers(buttons: list[str]) -> set[int]:
    ns = set()
    functions = make_functions(buttons)
    for i in range(len(buttons)):
        for j in range(len(buttons)):
            for k in range(len(buttons)):
                ns.add(functions[k](functions[j](functions[i](0))))
    return ns


def find_all_numbers_2(buttons: list[str]) -> set[int]:
    ns = {0}
    functions = make_functions(buttons)
    next_ns = [0]
    while next_ns:
        next_next_ns = []
        for p in next_ns:
            for f in functions:
                q = f(p)
                if q < 10000 and q not in ns:
                    next_next_ns.append(q)
                    ns.add(q)
        next_ns = next_next_ns
    return ns


def solve_1(buttons: list[str]) -> int:
    return sum(find_all_numbers(buttons))


def solve_2(buttons: list[str]) -> int:
    return sum(find_all_numbers_2(buttons))


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    buttons = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(buttons))
    if "2" in argv:
        print(solve_2(buttons))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
