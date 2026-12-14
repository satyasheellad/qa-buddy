from src.bot import ask

MAX_HISTORY = 10  # keep the last 10 messages (5 exchanges)


def trim_history(history: list, limit: int = MAX_HISTORY) -> list:
    """Keep only the most recent messages so costs stay small."""
    return history[-limit:]


def main() -> None:
    print("QA Buddy ready. Type 'reset' to start over, 'quit' to exit.")
    history: list = []
    while True:
        prompt = input("\nYou: ").strip()
        if prompt.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if prompt.lower() == "reset":
            history = []
            print("Conversation cleared.")
            continue
        if not prompt:
            continue
        try:
            answer = ask(prompt, history=history)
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