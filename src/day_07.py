import re
from typing import NamedTuple

import numpy as np


class Equation(NamedTuple):
    terms: dict[str, float]  # {variable: coefficient, ...}
    value: complex


def parse(lines: list[str]) -> list[Equation]:
    equations = []
    for line in lines:
        variables = re.findall(r"[A-Z]+", line)
        value_match = re.search(r"[+-]?\d+,[+-]?\d+", line)
        coefficients = []
        match len(variables):
            case 1:  # a = value
                coefficients = [1.0]
            case 2:  # a = b + value => a - b = value
                coefficients = [1.0, -1.0]
            case 3:  # a = (b + c) / 2 => a - 0.5*b - 0.5*c = 0
                coefficients = [1.0, -0.5, -0.5]
        terms = {var: c for var, c in zip(variables, coefficients)}
        value = complex(*map(int, value_match.group().split(","))) if value_match else 0j
        equations.append(Equation(terms, value))
    return equations


def solver(equations: list[Equation], target: str):
    variables = sorted({var for equation in equations for var in equation.terms})
    indices = {var: i for i, var in enumerate(variables)}

    # Solving Mx = y
    M = np.zeros((len(equations), len(variables)), dtype=complex)
    for row, equation in enumerate(equations):
        cols = [indices[var] for var in equation.terms]
        M[row, cols] = list(equation.terms.values())

    y = np.array([equation.value for equation in equations], dtype=complex)

    solution, _, _, _ = np.linalg.lstsq(M, y)
    positions = dict(zip(variables, solution))
    return f"{round(positions[target].real)},{round(positions[target].imag)}"


def part_1(equations: list[Equation], target: str = "SHOVEL"):
    return solver(equations, target)


def part_2(equations: list[Equation], target: str = "X"):
    return solver(equations, target)
