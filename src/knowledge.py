import re
from pathlib import Path


PAGE_MARKER = re.compile(r"<!-- page (\d+) -->")
MAX_PASSAGE_CHARS = 3000 
STOP_WORDS = {
    "the", "and", "for", "are", "was", "were", "what", "which", "who", "how",
    "does", "did", "with", "this", "that", "from", "have", "has", "not", "you",
    "your", "can", "about", "into", "than", "then", "when", "where", "why",
    "will", "would", "should", "could", "any", "all", "its", "our", "their",
} #Everyday words ("the", "what") ignored when matching


def load_documents(knowledge_dir) -> list:
    """Read every .md file and split it into pages (called passages)."""
    folder = Path(knowledge_dir)
    if not folder.is_dir():
        return []
    passages = []
    for md_file in sorted(folder.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        parts = PAGE_MARKER.split(text) #Cuts each file at your <!-- page N --> labels
        if len(parts) == 1:
            if text.strip():
                passages.append({"source": md_file.name, "page": None, "text": text.strip()})
            continue
        for i in range(1, len(parts), 2):
            body = parts[i + 1].strip()
            if body:
                passages.append({"source": md_file.name, "page": int(parts[i]), "text": body})
    return passages


def _words(text: str) -> list:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if len(w) > 2 and w not in STOP_WORDS]


def search_documents(passages: list, question: str, limit: int = 3) -> list:
    """Return the passages that share the most words with the question."""
    terms = set(_words(question))
    if not terms:
        return []
    needed = min(2, len(terms))  # two-word questions need both words on the page
    scored = []
    for passage in passages:
        counts = {}
        for word in _words(passage["text"]):
            if word in terms:
                counts[word] = counts.get(word, 0) + 1
        if len(counts) < needed:
            continue
        score = sum(min(count, 3) for count in counts.values())
        scored.append((score, passage))
    scored.sort(key=lambda item: (-item[0], item[1]["source"], item[1]["page"] or 0))
    return [passage for _, passage in scored[:limit]]


def build_context(passages: list) -> str:
    """Format passages with citation headers for Claude."""
    blocks = []
    for passage in passages:
        page = passage["page"] if passage["page"] is not None else "n/a"
        text = passage["text"][:MAX_PASSAGE_CHARS] # Caps each page's size so a huge page can't run up your bill
        blocks.append(f"[source: {passage['source']}, page {page}]\n{text}")
    return "\n\n".join(blocks)