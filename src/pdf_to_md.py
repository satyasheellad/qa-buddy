import re
from pathlib import Path

from markitdown import MarkItDown

def clean_markdown(text: str) -> str:
    """Tidy converter output: label each page and remove extra blank lines."""
    parts = []
    for number, page in enumerate(text.split("\f"), start=1):
        page = re.sub(r"[ \t]+\n", "\n", page)
        page = re.sub(r"\n{3,}", "\n\n", page).strip()
        if page:
            parts.append(f"<!-- page {number} -->\n\n{page}")
    return ("\n\n".join(parts) + "\n") if parts else ""


def convert_pdf(pdf_path, output_dir, converter=None) -> Path:
    """Convert one PDF to a Markdown file and return the new file's path."""
    pdf_path = Path(pdf_path)
    output_dir = Path(output_dir)
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF file: {pdf_path.name}")
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    output_dir.mkdir(parents=True, exist_ok=True)
    converter = converter or MarkItDown()
    result = converter.convert(str(pdf_path))
    out_file = output_dir / f"{pdf_path.stem}.md"
    out_file.write_text(clean_markdown(result.text_content), encoding="utf-8")
    return out_file


def convert_folder(source_dir, output_dir, converter=None) -> list:
    """Convert every PDF in a folder. One bad PDF must not stop the rest."""
    source_dir = Path(source_dir)
    if not source_dir.is_dir():
        raise FileNotFoundError(f"Folder not found: {source_dir}")
    converted = []
    for pdf in sorted(source_dir.glob("*.pdf")):
        try:
            converted.append(convert_pdf(pdf, output_dir, converter))
            print(f"Converted: {pdf.name}")
        except Exception as error:
            print(f"Skipped {pdf.name} ({type(error).__name__})")
    return converted


def main() -> None:
    source = input("Folder with PDFs: ").strip().strip('"')
    target = input("Folder to save Markdown: ").strip().strip('"')
    files = convert_folder(source, target)
    print(f"\nDone. {len(files)} file(s) converted.")


if __name__ == "__main__":
    main()