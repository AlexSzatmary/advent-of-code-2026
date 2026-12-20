import os

import pytest
from run_05 import parse, solve_1, find_all_numbers, solve_2


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> list[str]:
    return parse(load("inex-05-1.txt"))


def test_parse(data_1: list[str]) -> None:
    for button, ref in zip(
        data_1, "[9] [*9] [/2] [1->9] [oct] [bksp]".split(), strict=True
    ):
        assert button == ref


def test_find_all_numbers(data_1: list[str]) -> None:
    ref = {
        0,
        1,
        2,
        4,
        5,
        8,
        9,
        11,
        13,
        36,
        40,
        49,
        81,
        89,
        99,
        119,
        121,
        143,
        729,
        819,
        891,
        999,
    }
    assert find_all_numbers(data_1) == ref


def test_solve_1(data_1: list[str]) -> None:
    assert solve_1(data_1) == 4268


def test_solve_2(data_1: list[str]) -> None:
    assert solve_2(data_1) == 35332647
