import os

import pytest
from run_06 import parse, solve_1


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> list[tuple[int, list[int]]]:
    return parse(load("inex-06-1.txt"))


def test_parse(data_1: list[tuple[int, list[int]]]) -> None:
    assert len(data_1) == 7
    assert data_1[3][0] == 5
    assert data_1[3][1] == [7, 6, 2]


def test_solve_1(data_1: list[tuple[int, list[int]]]) -> None:
    assert solve_1(data_1) == 6
