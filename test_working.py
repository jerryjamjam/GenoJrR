import pytest
import sys
from working import main

def test_main_output(monkeypatch, capfd):
    monkeypatch.setattr('builtins.input', lambda _: "8:00 PM to 8:00 AM")

    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20:00 to 08:00"

def test_main_to(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "8 AM 5 PM")
    with pytest.raises(ValueError):
        main()

def test_main_range(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "13 AM 13 PM")
    with pytest.raises(ValueError):
        main()


    converted_time1 = None
    converted_time2 = None
    if part1 == "AM":
        converted_time1 = time1 if time1 != "12" else "00"
    elif part1 == "PM":
        converted_time1 = time1 if time1 == "12" else str(int(time1)+12)
    if part2 == "AM":
        converted_time2 = time2 if time2 != "12" else "00"
    elif part2 == "PM":
        converted_time2 = time2 if time2 == "12" else str(int(time2)+12)
