from types import SimpleNamespace

import pytest

from src.pdf_to_md import clean_markdown, convert_folder, convert_pdf


class FakeConverter:
    """Stands in for the real converter so tests need no real PDFs."""

    def __init__(self, text="Hello"):
        self.text = text

    def convert(self, path):
        return SimpleNamespace(text_content=self.text)


class BrokenConverter:
    def convert(self, path):
        raise RuntimeError("cannot read")


def make_pdf(folder, name="doc.pdf"):
    pdf = folder / name
    pdf.write_bytes(b"%PDF-fake")
    return pdf


def test_convert_pdf_writes_markdown_file(tmp_path):
    pdf = make_pdf(tmp_path)
    out = convert_pdf(pdf, tmp_path / "out", FakeConverter("Hello world"))
    assert out.name == "doc.md"
    assert "Hello world" in out.read_text(encoding="utf-8")


def test_convert_pdf_rejects_non_pdf(tmp_path):
    notes = tmp_path / "notes.txt"
    notes.write_text("hi")
    with pytest.raises(ValueError):
        convert_pdf(notes, tmp_path / "out", FakeConverter())


def test_convert_pdf_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        convert_pdf(tmp_path / "missing.pdf", tmp_path / "out", FakeConverter())


def test_convert_folder_converts_all_pdfs(tmp_path):
    make_pdf(tmp_path, "a.pdf")
    make_pdf(tmp_path, "b.pdf")
    files = convert_folder(tmp_path, tmp_path / "out", FakeConverter())
    assert sorted(f.name for f in files) == ["a.md", "b.md"]


def test_convert_folder_skips_bad_pdf_and_continues(tmp_path):
    make_pdf(tmp_path, "a.pdf")
    files = convert_folder(tmp_path, tmp_path / "out", BrokenConverter())
    assert files == []


def test_convert_folder_missing_folder(tmp_path):
    with pytest.raises(FileNotFoundError):
        convert_folder(tmp_path / "nope", tmp_path / "out", FakeConverter())


def test_clean_markdown_labels_pages():
    result = clean_markdown("First page\fSecond page")
    assert "<!-- page 1 -->\n\nFirst page" in result
    assert "<!-- page 2 -->\n\nSecond page" in result


def test_clean_markdown_removes_form_feed_and_extra_blank_lines():
    result = clean_markdown("A\n\n\n\nB\f")
    assert "\f" not in result
    assert "A\n\nB" in result


def test_clean_markdown_empty_text():
    assert clean_markdown("") == ""