import hashlib
import json
from pathlib import Path

from src.pdf_to_md import convert_pdf

MANIFEST_NAME = "manifest.json"

#Reads the file in chunks, so even a big PDF doesn't fill memory
def file_fingerprint(path) -> str:
    """Return a fingerprint (SHA-256) of a file's contents."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()

#If the ledger is missing or damaged, start fresh instead of crashing
def load_manifest(output_dir) -> dict:
    """Read the ledger. A missing or damaged ledger counts as empty."""
    path = Path(output_dir) / MANIFEST_NAME
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def save_manifest(output_dir, manifest: dict) -> None:
    path = Path(output_dir) / MANIFEST_NAME
    path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def sync_folder(source_dir, output_dir, converter=None) -> dict:
    """Make the Markdown folder match the PDF folder. Return what happened."""
    source_dir = Path(source_dir)
    output_dir = Path(output_dir)
    if not source_dir.is_dir():
        raise FileNotFoundError(f"Folder not found: {source_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest = load_manifest(output_dir)
    report = {"added": [], "updated": [], "unchanged": [], "removed": [], "failed": []}
    current = {}
    pdfs = sorted(source_dir.glob("*.pdf"))
    present = {pdf.name for pdf in pdfs}

    for pdf in pdfs:
        fingerprint = file_fingerprint(pdf)
        previous = manifest.get(pdf.name)
        md_file = output_dir / f"{pdf.stem}.md"
        if previous and previous.get("sha256") == fingerprint and md_file.is_file(): #Skip only if the content is unchanged and its Markdown still exists, so deleted output heals itself
            report["unchanged"].append(pdf.name)
            current[pdf.name] = previous
            continue
        try:
            convert_pdf(pdf, output_dir, converter)
        except Exception as error:
            print(f"Failed: {pdf.name} ({type(error).__name__})")
            report["failed"].append(pdf.name)
            if previous:
                current[pdf.name] = previous
            continue
        report["updated" if previous else "added"].append(pdf.name)
        current[pdf.name] = {"sha256": fingerprint, "markdown": md_file.name}

    for name, record in manifest.items():
        if name not in present:
            md_name = Path(record.get("markdown", "")).name  # .name blocks paths like ..\.. 
            if md_name:
                target = output_dir / md_name
                if target.is_file():
                    target.unlink()
            report["removed"].append(name)

    save_manifest(output_dir, current)
    return report


def main() -> None:
    source = input("Folder with PDFs: ").strip().strip('"')
    target = input("Folder for Markdown: ").strip().strip('"')
    report = sync_folder(source, target)
    for bucket, names in report.items():
        print(f"{bucket:>9}: {len(names)} {names if names else ''}")


if __name__ == "__main__":
    main()