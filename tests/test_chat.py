from src.chat import MAX_HISTORY, trim_history


def test_trim_history_keeps_latest_messages():
    history = [{"role": "user", "content": str(i)} for i in range(15)]
    trimmed = trim_history(history)
    assert len(trimmed) == MAX_HISTORY
    assert trimmed[-1]["content"] == "14"


def test_trim_history_short_list_unchanged():
    history = [{"role": "user", "content": "hi"}]
    assert trim_history(history) == history