def greet(name):
    return f"Hello, {name}! I am QA Buddy."


def farewell(name: str) -> str:
    """Return a farewell message for the given name."""
    return f"Goodbye, {name}! I am QA Buddy."


# function that returns the greeting in uppercase

def shout(name):
    return greet(name).upper()


if __name__ == "__main__":
    print(greet("Satya"))