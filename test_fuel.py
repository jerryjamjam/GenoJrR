from fuel import convert, gauge

def test_convert():
    assert convert("1/2") == 50
    assert convert("0/1") == 0


def test_gauge():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(50) == "50%"
