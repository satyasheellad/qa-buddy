from types import SimpleNamespace

import pytest

from src.bot import DOCS_PROMPT, NOT_FOUND, ask, ask_docs


class FakeClient:
    """Stands in for Claude so tests cost nothing."""

    def __init__(self, reply="Fake answer"):
        self.reply = reply
        self.last_call = None
        self.messages = self

    def create(self, **kwargs):
        self.last_call = kwargs
        block = SimpleNamespace(type="text", text=self.reply)
        return SimpleNamespace(content=[block])


def make_knowledge(folder):
    (folder / "guide.md").write_text(
        "<!-- page 3 -->\n\nRisk management means finding and handling each risk.",
        encoding="utf-8",
    )
    return folder


def test_ask_docs_not_found_skips_api_call(tmp_path):
    fake = FakeClient()
    answer = ask_docs("quantum entanglement", client=fake, knowledge_dir=make_knowledge(tmp_path))
    assert answer == NOT_FOUND
    assert fake.last_call is None


def test_ask_docs_sends_excerpts_and_rules(tmp_path):
    fake = FakeClient()
    ask_docs("What is risk management?", client=fake, knowledge_dir=make_knowledge(tmp_path))
    assert fake.last_call["system"] == DOCS_PROMPT
    sent = fake.last_call["messages"][-1]["content"]
    assert "<documents>" in sent
    assert "[source: guide.md, page 3]" in sent
    assert "What is risk management?" in sent


def test_ask_docs_returns_claude_text(tmp_path):
    fake = FakeClient("Risk management is handling risks (guide.md, page 3).")
    answer = ask_docs("What is risk management?", client=fake,
                      knowledge_dir=make_knowledge(tmp_path))
    assert "guide.md, page 3" in answer


def test_ask_docs_blank_question_rejected(tmp_path):
    with pytest.raises(ValueError):
        ask_docs("   ", client=FakeClient(), knowledge_dir=tmp_path)


def test_ask_accepts_custom_system_prompt():
    fake = FakeClient()
    ask("Hi", client=fake, system="Custom rules")
    assert fake.last_call["system"] == "Custom rules"

def test_docs_prompt_contains_exact_not_found_sentence():
    assert NOT_FOUND in DOCS_PROMPT