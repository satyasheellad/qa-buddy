from src.hello import count_words, farewell, greet, shout


def test_greet_includes_name():
    assert "Satya" in greet("Satya")


def test_shout_normal_name():
    assert shout("Satya") == "HELLO, SATYA! I AM QA BUDDY."


def test_shout_empty_name():
    assert shout("") == "HELLO, ! I AM QA BUDDY."


def test_farewell_normal_name():
    assert farewell("Satya") == "Goodbye, Satya! I am QA Buddy."


def test_farewell_empty_name():
    assert farewell("") == "Goodbye, ! I am QA Buddy."


def test_count_words():
    assert count_words("QA Buddy makes testing easier") == 5


def test_count_words_empty_text():
    assert count_words("   ") == 0