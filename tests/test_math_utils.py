# from mycode.math_utils import add, divide
#
# def test_add_basic():
#     assert add(1, 2) == 4
#     assert add(-1, 1) == 0
#     assert add(0, 0) == 0

from mycode.math_utils import add, divide
import pytest


class TestMathUtils:
    def test_add_basic(self):
        assert add(1, 2) == 3

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_divide_normal(self):
        assert divide(6, 3) == 2

    # def test_divide_by_zero(self):
    #     with pytest.raises(ZeroDivisionError):
    #         divide(1, 0)

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(1, 0)