import functools
import importlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

import pytest
from aocd import get_data

ROOT_DIR = Path(__file__).resolve().parent
YEAR = int(re.search(r"\d+", ROOT_DIR.name)[0])


@dataclass(frozen=True)
class Example:
    lines: list[str]
    part_1: int | str | None = None
    part_2: int | str | None = None


@dataclass(frozen=True)
class DayBundle:
    day: int
    module: ModuleType
    actual_lines: list[str] | None
    examples: list[Example]


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--day",
        default=None,
    )


def discover_days(config: pytest.Config) -> list[int]:
    src_dir = ROOT_DIR / "src"
    all_days = sorted(int(m[1]) for path in src_dir.glob("day_*.py") if (m := re.fullmatch(r"day_(\d+)", path.stem)))
    selected = config.getoption("--day")
    if selected == "latest":
        return all_days[-1:]
    if selected is not None:
        return [int(selected)]
    return all_days


def load_examples(day: int) -> list[Example]:
    path = ROOT_DIR / "examples" / f"day_{day:02d}.json"
    if not path.exists():
        return []
    examples_data = json.loads(path.read_text(encoding="utf-8"))
    return [
        Example(
            lines=item["input"].splitlines(),
            part_1=item.get("part_1"),
            part_2=item.get("part_2"),
        )
        for item in examples_data
    ]


@functools.cache
def load_day(day: int) -> DayBundle:
    module = importlib.import_module(f"src.day_{day:02d}")
    actual_lines = get_data(day=day, year=YEAR).splitlines()

    return DayBundle(
        day=day,
        module=module,
        actual_lines=actual_lines,
        examples=load_examples(day),
    )


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    days = discover_days(metafunc.config)

    if "part_1_example" in metafunc.fixturenames:
        params = [
            pytest.param(bundle.module, ex, id=f"day_{bundle.day:02d}-ex_{i}")
            for day in days
            for bundle in [load_day(day)]
            for i, ex in enumerate(bundle.examples)
            if ex.part_1 is not None
        ]
        metafunc.parametrize(("module", "part_1_example"), params)

    elif "part_2_example" in metafunc.fixturenames:
        params = [
            pytest.param(bundle.module, ex, id=f"day_{bundle.day:02d}-ex_{i}")
            for day in days
            for bundle in [load_day(day)]
            for i, ex in enumerate(bundle.examples)
            if ex.part_2 is not None
        ]
        metafunc.parametrize(("module", "part_2_example"), params)

    elif "actual_lines" in metafunc.fixturenames:
        params = [
            pytest.param(bundle.module, bundle.actual_lines, id=f"day_{bundle.day:02d}")
            for day in days
            for bundle in [load_day(day)]
        ]
        metafunc.parametrize(("module", "actual_lines"), params)
