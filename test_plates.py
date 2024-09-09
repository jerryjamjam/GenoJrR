
import plates
from plates import is_valid



def test_is_valid_platelessthan2():
    assert is_valid("a") == False

def test_is_valid_plategreater6():
    assert is_valid("aeo1111") == False


