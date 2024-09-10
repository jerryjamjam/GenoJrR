from fuel import convert, gauge

def test_convert():
    assert convert("1/2") == 50

def test_convert():
    assert convert("-1") is None

def test_convert():
    assert convert("2/1") is None

def test_gauge():
    assert gauge(1/1) == "F"

def test_gauge():
    assert gauge(0/0) == "E"

def test_gauge():
    assert gauge(1/2) == 50



