import pytest
import plates
from plates import main, is_valid

def test_is_valid_alnum():
    assert is_valid("aeo.12") == False

def test_is_valid_1stalnum():
    assert is_valid("aeo.12") == False

def test_is_valid_plategreater6():
    assert is_valid("aeo1111") == False

def test_is_valid_platelessthan2():
    assert is_valid("a") == False

def test_is_valid_0indexisalpha():
    assert is_valid("111sfaf") == False

def test_invalid_plate_exit():
    with pytest.raises(SystemExit) as e:
        main("aeo.12")  # Test with invalid plate
    assert e.type == SystemExit
    assert e.value.code == 1
