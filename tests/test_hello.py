from src.hello import farewell, greet, shout


def test_greet_includes_name():
    assert "Satya" in greet("Satya")


def test_shout_is_uppercase():
    assert shout("Satya") == "HELLO, SATYA! I AM QA BUDDY."


def test_farewell_includes_name():
    assert farewell("Satya") == "Goodbye, Satya! I am QA Buddy."