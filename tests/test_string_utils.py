from tarfile import TruncatedHeaderError

from mycode.string_utils import is_palindrome, safe_int
import pytest

class TestStringUtils:
    def test_1(self):
        assert is_palindrome("level")

    def test_2(self):
        assert is_palindrome("A man a plan a canal Panama")

    def test_3(self):
        assert is_palindrome("ldadel") is False

    def test_4(self):
        assert is_palindrome("k")
        assert is_palindrome("")

class TestSafeInt:
    def test_5(self):
        with pytest.raises(ValueError):
            # safe_int("123")
            safe_int("abc")

@pytest.mark.parametrize(
    "s, expected",
    [
        ("level", True),
        ("A man a plan a canal Panama", True),
        ("ldadel", False),
        ("k", True),
        ("", True),
    ],
    ids=[
        "basic",
        "with_spaces_and_case",
        "not_palindrome",
        "single_char",
        "empty_string",
    ]
)
def test_is_palindrome_param(s, expected):
    assert is_palindrome(s) is expected
