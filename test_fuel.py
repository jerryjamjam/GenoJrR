from fuel import convert

def test_convert():
    assert convert("1/2") == 50
    assert convert("2/1") == None
    assert convert("-1") == None





