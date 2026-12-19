import os

import pytest
from run_03 import parse, solve_1


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> list[str]:
    return parse(load("inex-03-1.txt"))


@pytest.fixture
def data_all() -> list[list[str]]:
    return [parse(load(f"inex-03-{i}.txt")) for i in range(1, 11)]


def test_parse(data_1: list[str]) -> None:
    assert len(data_1) == 5
    assert len(data_1[0]) == 5
    assert data_1[0] == "#...#"


def test_solve_1(data_all: list[list[str]]) -> None:
    assert solve_1(data_all[0]) == 1
    assert solve_1(data_all[1]) == 1
    assert solve_1(data_all[2]) == 1
    assert solve_1(data_all[3]) == 1
    assert solve_1(data_all[4]) == 2
    assert solve_1(data_all[5]) == 2
    assert solve_1(data_all[6]) == 2
    assert solve_1(data_all[7]) == 2
    assert solve_1(data_all[8]) == 5
    assert solve_1(data_all[9]) == 30
