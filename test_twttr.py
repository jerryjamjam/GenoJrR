import pytest
from twttr import shorten
from twttr import main


def test_main():
    with pytest.raises(SystemExit) as e:
        main("hello1")
    assert e.type == SystemExit
    assert e.value.code == 1

    with pytest.raises(SystemExit) as e:
        main("hello!")
    assert e.type == SystemExit
    assert e.value.code == 1
    
def test_shorten():
    assert shorten("Hello") == "Hll"
    assert shorten("Goodbye") == "Gdby"
    assert shorten("") == ""
    assert shorten("aeiouAEIOU") == ""





