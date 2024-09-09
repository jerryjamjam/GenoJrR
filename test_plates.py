
import plates
from plates import is_valid

def test_is_valid_alnum():
    assert is_valid("aeo.12") == False

def test_is_valid_1stalnum():
    assert is_valid("aeo.12") == False

def test_is_valid_plategreater6():
    assert is_valid("aeo1111") == False

def test_is_valid_platelessthan2():
    assert is_valid("a") == False

def test_is_valid_0indexisalpha():
    assert is_valid("1AB23C") == False

def test_is_valid_numplacement():
    assert is_valid("AB12C3") == False

def test_is_valid_alnum():
    assert is_valid("ABC123") == True
