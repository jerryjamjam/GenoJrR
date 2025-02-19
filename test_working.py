import pytest
from working import main

def test_main_output(monkeypatch, capfd):
    monkeypatch.setattr('builtins.input', lambda _: "8:00 PM to 8:00 AM")

    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20:00 to 08:00"

def test_main_to():
    with pytest.raises(ValueError):
        main("9 AM 5 PM")

