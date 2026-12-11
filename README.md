# qa-buddy
Hands on learning, build a qa-buddy

# QA Buddy
A chatbot that answers questions from our documents and performs small actions, with approval.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

## When to use .venv
- Activate it for anything that starts with python or pip.
- Git commands and file editing do not need it.
- No (.venv) at the start of the prompt means it is off. Activate it before running Python.