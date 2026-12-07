from itertools import product


def parse(lines: list[str]) -> set[complex]:
    return {complex(a, b) for a, line in enumerate(lines) for b, char in enumerate(line) if char == "#"}


def are_in_square(trees: set[complex], tree_a: complex, tree_b: complex) -> bool:
    side_length = (tree_b - tree_a) * -1j
    return tree_a + side_length in trees and tree_b + side_length in trees


def part_1(trees: set[complex]) -> int:
    return sum(are_in_square(trees, a, b) for a, b in product(trees, trees) if b.real == a.real and b.imag > a.imag)


def part_2(trees: set[complex]) -> int:
    return sum(are_in_square(trees, a, b) for a, b in product(trees, trees) if b.real >= a.real and b.imag > a.imag)
