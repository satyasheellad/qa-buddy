from src.knowledge import (
    MAX_PASSAGE_CHARS,
    build_context,
    load_documents,
    search_documents,
)

PASSAGES = [
    {"source": "a.md", "page": 1, "text": "Testing strategy and test planning basics"},
    {"source": "a.md", "page": 2, "text": "Risk management and risk tolerance in AI systems"},
    {"source": "b.md", "page": 5, "text": "Unrelated cooking recipes"},
]


def write_md(folder, name, text):
    (folder / name).write_text(text, encoding="utf-8")


def test_load_documents_splits_pages(tmp_path):
    write_md(tmp_path, "guide.md",
             "<!-- page 1 -->\n\nIntro text\n\n<!-- page 2 -->\n\nRisk details")
    passages = load_documents(tmp_path)
    assert [(p["source"], p["page"]) for p in passages] == [("guide.md", 1), ("guide.md", 2)]
    assert passages[1]["text"] == "Risk details"


def test_load_documents_without_page_markers(tmp_path):
    write_md(tmp_path, "notes.md", "Just plain notes")
    assert load_documents(tmp_path) == [
        {"source": "notes.md", "page": None, "text": "Just plain notes"}
    ]


def test_load_documents_missing_folder(tmp_path):
    assert load_documents(tmp_path / "nope") == []


def test_load_documents_ignores_non_markdown(tmp_path):
    (tmp_path / "manifest.json").write_text("{}")
    assert load_documents(tmp_path) == []


def test_search_ranks_best_page_first():
    result = search_documents(PASSAGES, "What is risk management?")
    assert result[0]["page"] == 2


def test_search_no_match():
    assert search_documents(PASSAGES, "quantum entanglement") == []


def test_search_only_stop_words():
    assert search_documents(PASSAGES, "what is the") == []


def test_search_respects_limit():
    many = [{"source": "a.md", "page": n, "text": "risk"} for n in range(1, 8)]
    assert len(search_documents(many, "risk", limit=3)) == 3


def test_build_context_has_citations():
    text = build_context([PASSAGES[1]])
    assert "[source: a.md, page 2]" in text
    assert "Risk management" in text


def test_build_context_truncates_long_text():
    long_passage = {"source": "a.md", "page": 1, "text": "x" * (MAX_PASSAGE_CHARS + 500)}
    assert build_context([long_passage]).count("x") == MAX_PASSAGE_CHARS

def test_search_needs_both_words_for_two_word_questions():
    passages = [{"source": "a.md", "page": 1, "text": "human capital and workforce"}]
    assert search_documents(passages, "capital France") == []