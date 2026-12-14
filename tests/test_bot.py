from types import SimpleNamespace

import pytest

from src.bot import SYSTEM_PROMPT, ask


class FakeClient:
    """Stands in for Claude so tests cost nothing."""

    def __init__(self, reply="Hello from fake Claude"):
        self.reply = reply
        self.last_call = None
        self.messages = self  # lets the code call fake.messages.create(...)

    def create(self, **kwargs):
        self.last_call = kwargs
        block = SimpleNamespace(type="text", text=self.reply)
        return SimpleNamespace(content=[block])


def test_ask_returns_claude_text():
    fake = FakeClient("Testing is fun")
    assert ask("What is QA?", client=fake) == "Testing is fun"


def test_ask_sends_system_prompt_and_question():
    fake = FakeClient()
    ask("What is QA?", client=fake)
    assert fake.last_call["system"] == SYSTEM_PROMPT
    assert fake.last_call["messages"][-1] == {"role": "user", "content": "What is QA?"}


def test_ask_includes_history():
    fake = FakeClient()
    history = [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello"},
    ]
    ask("Next question", history=history, client=fake)
    assert len(fake.last_call["messages"]) == 3


def test_ask_empty_prompt_is_rejected():
    with pytest.raises(ValueError):
        ask("   ", client=FakeClient())