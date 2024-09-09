
import plates
from plates import is_valid



def test_is_valid_platelessthan2():
    assert is_valid("a") == False

def test_is_valid_zerofirst():
    assert is_valid("ABC012") == False

def test_is_valid_alnum():
    assert is_valid("ABC!23") == False

def test_is_valid_plategreater6():
    assert is_valid("aeo1111") == False


