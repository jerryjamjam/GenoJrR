import pytest
from twttr import shorten

def test_shorten():
    assert shorten("Hello") == "Hll"
    assert shorten("Goodbye") == "Gdb"
    assert shorten("") == ""
    assert shorten("BCDFG") == "BCDFG"
    assert shorten("aeiouyAEIOUY") == ""
