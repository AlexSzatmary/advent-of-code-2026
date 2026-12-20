import os

import pytest
from run_04 import parse, solve_1, compress_barcode, solve_2


def load(file_name: str) -> list[str]:
    inex_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(inex_path) as hin:
        lines = hin.readlines()
    return lines


@pytest.fixture
def data_1() -> list[str]:
    return parse(load("inex-04-1.txt"))


@pytest.fixture
def data_2() -> list[str]:
    return parse(load("inex-04-2.txt"))


def test_parse(data_1: list[str]) -> None:
    assert len(data_1) == 6
    assert len(data_1[0]) == 10
    assert data_1[-1] == "???"


def test_compress_barcode(data_1: list[str]) -> None:
    references = ["rgb", "vr", "o?yv?", "?vbg", "b", "?"]
    for barcode, reference in zip(data_1, references, strict=True):
        assert compress_barcode(barcode) == reference


def test_solve_1(data_1: list[str]) -> None:
    assert solve_1(data_1) == 16


def test_solve_2(data_2: list[str]) -> None:
    assert solve_2(data_2) == 16
