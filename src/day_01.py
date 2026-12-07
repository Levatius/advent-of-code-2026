from collections import Counter
from math import prod


def parse(lines: list[str]) -> Counter:
    return Counter(map(int, lines))


def part_1(counts: Counter, n: int = 3) -> int:
    return prod([count[0] for count in counts.most_common(n)])


def part_2(counts: Counter, n: int = 3) -> int:
    return prod([count[0] for count in counts.most_common()][-n:])
