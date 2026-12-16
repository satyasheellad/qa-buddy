from pathlib import Path
from types import SimpleNamespace

import pytest

from src.pdf_sync import MANIFEST_NAME, file_fingerprint, load_manifest, sync_folder


class FakeConverter:
    """Stands in for the real converter and counts how often it is used."""

    def __init__(self):
        self.calls = 0

    def convert(self, path):
        self.calls += 1
        text = Path(path).read_bytes().decode()
        return SimpleNamespace(text_content=f"converted {text}")


class PickyConverter(FakeConverter):
    def convert(self, path):
        if "bad" in Path(path).name:
            raise RuntimeError("cannot read")
        return super().convert(path)


def make_pdf(folder, name, content="v1"):
    pdf = folder / name
    pdf.write_bytes(f"%PDF {content}".encode())
    return pdf


def setup_dirs(tmp_path):
    source, output = tmp_path / "pdfs", tmp_path / "md"
    source.mkdir()
    return source, output


def test_first_sync_adds_everything(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "a.pdf")
    make_pdf(source, "b.pdf")
    report = sync_folder(source, output, FakeConverter())
    assert report["added"] == ["a.pdf", "b.pdf"]
    assert (output / "a.md").is_file()
    assert set(load_manifest(output)) == {"a.pdf", "b.pdf"}


def test_second_sync_skips_unchanged_files(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "a.pdf")
    fake = FakeConverter()
    sync_folder(source, output, fake)
    report = sync_folder(source, output, fake)
    assert report["unchanged"] == ["a.pdf"]
    assert fake.calls == 1


def test_changed_pdf_is_reconverted(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "a.pdf", "v1")
    sync_folder(source, output, FakeConverter())
    make_pdf(source, "a.pdf", "v2")
    report = sync_folder(source, output, FakeConverter())
    assert report["updated"] == ["a.pdf"]
    assert "v2" in (output / "a.md").read_text(encoding="utf-8")


def test_deleted_pdf_removes_markdown(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "a.pdf")
    sync_folder(source, output, FakeConverter())
    (source / "a.pdf").unlink()
    report = sync_folder(source, output, FakeConverter())
    assert report["removed"] == ["a.pdf"]
    assert not (output / "a.md").exists()
    assert load_manifest(output) == {}


def test_failed_pdf_does_not_stop_others(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "bad.pdf")
    make_pdf(source, "good.pdf")
    report = sync_folder(source, output, PickyConverter())
    assert report["failed"] == ["bad.pdf"]
    assert report["added"] == ["good.pdf"]


def test_missing_markdown_is_recreated(tmp_path):
    source, output = setup_dirs(tmp_path)
    make_pdf(source, "a.pdf")
    sync_folder(source, output, FakeConverter())
    (output / "a.md").unlink()
    report = sync_folder(source, output, FakeConverter())
    assert report["updated"] == ["a.pdf"]
    assert (output / "a.md").is_file()


def test_fingerprint_same_content_same_code(tmp_path):
    a = make_pdf(tmp_path, "a.pdf", "same")
    b = make_pdf(tmp_path, "b.pdf", "same")
    c = make_pdf(tmp_path, "c.pdf", "other")
    assert file_fingerprint(a) == file_fingerprint(b)
    assert file_fingerprint(a) != file_fingerprint(c)


def test_corrupt_manifest_is_ignored(tmp_path):
    (tmp_path / MANIFEST_NAME).write_text("{not json", encoding="utf-8")
    assert load_manifest(tmp_path) == {}


def test_sync_missing_source_folder(tmp_path):
    with pytest.raises(FileNotFoundError):
        sync_folder(tmp_path / "nope", tmp_path / "md", FakeConverter())