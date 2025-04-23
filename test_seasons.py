import pytest
import sys
from seasons import birth_date_conversion, word_conversion
from datetime import date

birthday = date(1999, 1, 1)
today = date(2000, 1, 1)

def test_birth_date_conversion():
    minutes = birth_date_conversion(birthday, today)
    assert minutes == 525600
    sys.exit(0)

word = 525600
def test_word_conversion():
    word = word_conversion(525600)
    assert word == "five hundred and twenty-five thousand, six hundred"
    sys.exit(0)
