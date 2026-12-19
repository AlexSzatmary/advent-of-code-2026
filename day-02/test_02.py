import os

import pytest
from run_02 import parse, solve_1, solve_2


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> str:
    return parse(load("inex-02-1.txt"))


def test_parse(data_1: str) -> None:
    assert data_1 == "obbvb"


def test_solve_1(data_1: str) -> None:
    assert solve_1(data_1) == 16
    assert solve_1("roygbv") == 11
    assert solve_1("vbgyor") == 30
    assert solve_1("vvvvvv") == 35


def test_solve_2(data_1: str) -> None:
    assert solve_2("rybryb") == 32
    assert solve_2("vrvbvg") == 33
    assert solve_2("groovyyoyo") == 55
    assert solve_2("roygbvroygbvroygbv") == 103
