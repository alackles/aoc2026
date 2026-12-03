import sys

COLORS = "roygbv"


def distance(program: str) -> int:
    pos = 0  # index into COLORS (mod 6); start at red
    total = 0
    for ch in program.strip():
        target = COLORS.index(ch)
        step = (target - pos) % 6 or 6  # same color -> full lap
        total += step
        pos = target
    return total


def check():
    cases = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}
    for prog, want in cases.items():
        got = distance(prog)
        assert got == want, (prog, got, want)
    print("examples ok")


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        print(distance(open(sys.argv[1]).read()))
