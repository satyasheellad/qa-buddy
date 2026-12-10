from src.hello import greet


def test_greet_includes_name():
    assert "Satya" in greet("Satya")