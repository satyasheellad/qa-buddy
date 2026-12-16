from src.bot import ask, ask_docs

MAX_HISTORY = 10  # keep the last 10 messages (5 exchanges)


def trim_history(history: list, limit: int = MAX_HISTORY) -> list:
    """Keep only the most recent messages so costs stay small."""
    return history[-limit:]


def main() -> None:
    print("QA Buddy ready. Commands: 'docs' (toggle document mode), 'reset', 'quit'.")
    history: list = []
    use_docs = False
    while True:
        prompt = input("\nYou: ").strip()
        if prompt.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if prompt.lower() == "reset":
            history = []
            print("Conversation cleared.")
            continue
        if prompt.lower() == "docs":
            use_docs = not use_docs
            history = []
            print(f"Document mode {'ON' if use_docs else 'OFF'}. Conversation cleared.")
            continue
        if not prompt:
            continue
        try:
            answer = (ask_docs if use_docs else ask)(prompt, history=history)
        except Exception as error:
            print(f"Sorry, something went wrong ({type(error).__name__}).")
            continue
        print(f"\nQA Buddy: {answer}")
        history += [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": answer},
        ]
        history = trim_history(history)


if __name__ == "__main__":
    main()