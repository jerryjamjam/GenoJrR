from fuel import convert

def test_convert():
    assert convert("1/2") == 50
    assert convert("0/1") == 0
    assert convert("-1/1") == None





