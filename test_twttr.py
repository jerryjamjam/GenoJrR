import pytest
from twttr import shorten
from twttr import main


def test_shorten():
    assert shorten("Hello") == "Hll"
    assert shorten("Goodbye") == "Gdby"
    assert shorten("") == ""
    assert shorten("aeiouAEIOU") == ""






