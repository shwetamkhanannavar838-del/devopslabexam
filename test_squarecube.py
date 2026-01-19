import pytest
from squarecube import square_cube

def test_square_cube_positive_number():
    num = 2
    expected_square=4
    expected_cube=8
    sq, cu = square_cube(num)
    assert sq == expected_square
    assert cu == expected_cube


def test_square_cube2():
    num = 3
    expected_square=9
    expected_cube=27
    sq, cu = square_cube(num)
    assert sq == expected_square
    assert cu == expected_cube


def test_square_cube3():
    num = 10
    expected_square=100
    expected_cube=1000
    sq, cu = square_cube(num)
    assert sq == expected_square
    assert cu == expected_cube