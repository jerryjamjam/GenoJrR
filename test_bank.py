import bank
import pytest
from bank import value

def test_value_hello():
    assert value("hello") == 0

def test_value_nothello():
    assert value("hi") == 20

def test_value_else():
    with pytest.raises(SystemExit):
        assert value("test") == 100

