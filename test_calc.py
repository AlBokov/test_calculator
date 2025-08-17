from function import addition, subtraction, division, multiplication
import pytest

def test_addition():
    assert addition(2,3) == 5

def test_subtraction():
    assert subtraction(8, 2) == 6

def test_division():
    assert division(4,2) == 2

def test_division_zero():
    assert division(4, 0) == "Делить на 0 нельзя!"

def test_multiplication():
    assert multiplication(5, 2) == 10
