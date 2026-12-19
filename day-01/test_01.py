import os

import pytest
from run_01 import parse, solve_1, solve_2


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> list[int]:
    return parse(load("inex-01.txt"))


def test_parse(data_1: list[int]) -> None:
    assert data_1[0] == 57
    assert data_1[-1] == 76
    assert len(data_1) == 21


def test_solve_1(data_1: list[int]) -> None:
    assert solve_1(data_1) == 186276


def test_solve_2(data_1: list[int]) -> None:
    assert solve_2(data_1) == 193050
