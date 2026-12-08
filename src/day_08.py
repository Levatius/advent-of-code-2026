import math
from typing import NamedTuple


class Parameters(NamedTuple):
    seed: str
    start: int
    length: int


def parse(lines: list[str]) -> Parameters:
    seed, start, length = [line.split()[-1] for line in lines]
    # 1-based index start is converted to 0-based index start
    return Parameters(seed, int(start) - 1, int(length))


def reduce_to_seed(m: int, seed: str) -> str:
    """
    Maps 0-based index `m` in the full string back to a 0-based index in `seed`
    m = len(seed) + prior_size + k
    - n is the 0-based index of the generated chunk containing m (chunk n has length n + 1)
    - prior_size = n * (n + 1) // 2 is the total length of all generated chunks before n
    - k is the 0-based offset from the start of chunk n (0 <= k <= n)
    """
    while m >= len(seed):
        # To find n, use the quadratic formula on n^2 + n - 2 * (m - len(seed)) + 2k and let k=0
        n = (-1 + math.isqrt(1 + 8 * (m - len(seed)))) // 2
        prior_size = n * (n + 1) // 2
        k = m - len(seed) - prior_size
        m = n + n - k
    return seed[m]


def part_1(params: Parameters) -> str:
    return "".join(reduce_to_seed(m, params.seed) for m in range(params.start, params.start + params.length))


def part_2(params: Parameters, extra_start: int = 100_000_000_000_000) -> str:
    return "".join(
        reduce_to_seed(m, params.seed)
        for m in range(params.start + extra_start, params.start + extra_start + params.length)
    )
