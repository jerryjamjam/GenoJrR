from fuel import convert

def test_convert():
    assert convert("1/2") == 50
    assert convert("0/1") == 0
    try:
        convert("-1/1")
    except ValueError:
        pass
    else:
        assert False, "Expected ValueError"




