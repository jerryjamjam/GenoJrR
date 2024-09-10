from fuel import convert, gauge

def test_convert():
    assert convert("1/2") == 50
    assert convert("2/1") == None
    assert convert("-1") == None

def test_gauge():
    assert gauge(1/1) == "F"
    assert gauge(0/0) == "E"
    assert gauge(1/2) == 50



