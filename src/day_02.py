from collections import Counter
from itertools import pairwise

_WAYPOINT_PATTERN = "roygbv"
WAYPOINTS = {w: i for i, w in enumerate(_WAYPOINT_PATTERN)}


def parse(lines: list[str]) -> list[str]:
    return list(lines[0])


def distance(a: str, b: str) -> int:
    return len(WAYPOINTS) - (WAYPOINTS[a] - WAYPOINTS[b]) % len(WAYPOINTS)


def part_1(program: list[str], initial_waypoint: str = "r") -> int:
    return sum(distance(a, b) for a, b in pairwise([initial_waypoint] + program))


def part_2(program: list[str]) -> int:
    counts = Counter(program)
    total = sum((count - 1) * len(WAYPOINTS) for count in counts.values())
    boundary_program = [w for w in "rvbgyo" if w in counts.keys()]
    total += part_1(boundary_program)
    return total
