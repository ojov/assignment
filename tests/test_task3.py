import pytest
from tasks.task3 import is_valid_password

def test_valid_password():
    # Length >= 8 and contains a number
    assert is_valid_password("hello123") == "valid"
    assert is_valid_password("Passw0rd") == "valid"

def test_too_short():
    # Length < 8
    assert is_valid_password("a1b") == "invalid"
    assert is_valid_password("1234567") == "invalid"

def test_no_number():
    # Length >= 8 but no number
    assert is_valid_password("password") == "invalid"
    assert is_valid_password("HelloWorld") == "invalid"

def test_short_and_no_number():
    # Length < 8 and no number
    assert is_valid_password("abcdefg") == "invalid"