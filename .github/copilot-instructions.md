# QA Buddy repository instructions

## Project purpose

QA Buddy is a learning project for building a documentation-based chatbot that answers questions and performs small actions with approval. The intended v1 actions are `create_ticket` (mock), `draft_test_cases`, and `summarize_doc`; `docs/design.md` contains the current design rules.

The current implementation is a small Python prototype, not yet a chatbot. `src/hello.py` provides greeting helpers, and `tests/test_hello.py` verifies their behavior.

## Environment and commands

This is a Windows/PowerShell repository. Use the project virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run the complete test suite:

```powershell
python -m pytest
```

Run one test file:

```powershell
python -m pytest tests/test_hello.py
```

Run one test:

```powershell
python -m pytest tests/test_hello.py::test_greet_includes_name
```

There is currently no build step and no configured lint command.

## Architecture

- `src/` contains application code. `src/hello.py` is the implemented prototype module.
- `tests/` contains pytest tests. Tests import modules from the `src` package namespace.
- `knowledge/` is reserved for source documents; PDF-derived Markdown files are intended to live there.
- `docs/design.md` defines the product direction and important behavior constraints.
- `LEARNING.md` records project setup and Git learning notes; it is not a runtime specification.

## Behavior and conventions

- Preserve the approved-action principle: future actions must ask for approval before executing.
- Preserve source attribution: answers should identify the source file and must not invent information.
- Reuse `greet(name)` for greeting behavior; derived formatting helpers such as `shout(name)` should call it instead of duplicating the greeting text.
- Keep pytest tests under `tests/` and name files `test_*.py`.
- Use direct imports of the form `from src.<module> import <function>` in tests.
- Keep implementation simple and educational unless the repository design explicitly calls for a larger architecture.

# QA Buddy: instructions for Copilot

- Language: Python 3.13. Source in src/, tests in tests/ (pytest), converted docs in knowledge/.
- Every new function needs a pytest test in tests/.
- Keep functions small, with type hints and a one-line docstring.
- Never hardcode secrets or API keys. Read them from environment variables (.env is git-ignored).
- Do not edit .venv or knowledge/ by hand.
- Any action that changes an external system (tickets, emails) must ask for approval first.
- Explain changes in plain language. The developer is new to Python.

- Run all Python, pip and pytest commands inside the project virtual environment (.venv).
  If it is not active, activate it first with .\.venv\Scripts\Activate.ps1.
- Git commands do not need the virtual environment.
- Never run pip install outside .venv. New libraries must also be added to requirements.txt.