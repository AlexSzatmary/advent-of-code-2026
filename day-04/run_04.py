import sys
import timeit


def parse(lines: list[str]) -> list[str]:
    return [line[:-1] for line in lines if line]


def compress_barcode(barcode: str) -> str:
    code = barcode
    for i in range(1, len(barcode) + 1):
        code = barcode[:i]
        fail = False
        for j in range(len(code), len(barcode)):
            jmod = j % len(code)
            if code[jmod] != barcode[j] and barcode[j] != "?":
                if code[jmod] == "?":
                    code = code[:jmod] + barcode[j] + code[jmod + 1 :]
                else:
                    fail = True
                    break
        if not fail:
            break
    return code


def solve_1(barcodes: list[str]) -> int:
    return sum(len(compress_barcode(bc)) for bc in barcodes)


def solve_2(barcodes: list[str]) -> int:
    return len(compress_barcode("".join(barcodes)))


def main(argv: list[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv
    if argv[0] == "python":
        argv = argv[1:]
    with open(argv[-1]) as hin:
        input_lines = hin.readlines()
    barcodes = parse(input_lines)
    start = timeit.default_timer()
    if "1" in argv:
        print(solve_1(barcodes))
    if "2" in argv:
        print(solve_2(barcodes))

    stop = timeit.default_timer()
    if "time" in argv:
        print("Time:", stop - start)


if __name__ == "__main__":
    sys.exit(main())
