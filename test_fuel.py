from fuel import convert, gauge

def test_convert():
    assert convert("1/2") == 50
    try:
        convert("-1/1")
    except ValueError:
        pass  # Test passes if ValueError is raised
    else:
        assert False

def test_gauge():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(50) == "50%"
