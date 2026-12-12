---
name: write-pytest-tests
description: Standards for writing pytest tests for QA Buddy functions. Use when adding or changing a function in src/, or when asked to write, review or improve tests.
---
# Writing tests for QA Buddy

## Steps
1. Find the function in src/ and read what it does.
2. Put tests in the matching file in tests/ (test_<module>.py).
3. For every function, write at least:
   - a normal case
   - an edge case (empty text, extra spaces, zero)
4. Name each test test_<function>_<scenario>, for example test_count_words_empty_text.
5. Keep each test focused on one main check, using simple example values.
6. Never call the real Claude API or any real external system in a test.
7. Run python -m pytest inside .venv and report the result.

## Output
End with a short plain-English list: the tests you added, and any case you could not cover.