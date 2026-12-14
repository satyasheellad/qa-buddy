from dotenv import load_dotenv
import anthropic

MODEL = "claude-haiku-5-5"
SYSTEM_PROMPT = (
    "You are QA Buddy, a helpful assistant for a QA team. "
    "Answer clearly and briefly. If you do not know something, say so. "
    "Never invent facts."
)


def make_client() -> anthropic.Anthropic:
    """Create the connection to Claude, reading the key from .env."""
    load_dotenv()
    return anthropic.Anthropic()


def ask(prompt: str, history: list | None = None, client=None) -> str:
    """Send a question to Claude and return the answer text."""
    if not prompt.strip():
        raise ValueError("Prompt must not be empty.")
    if client is None:
        client = make_client()
    messages = (history or []) + [{"role": "user", "content": prompt}]
    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    return "".join(b.text for b in response.content if b.type == "text")