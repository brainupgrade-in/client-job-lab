# Rules for the coding agent in this repo

This repo is a client's support-ticket tool. You help a developer deliver a client job.

- Read spec.md first. Build only what it asks for. If something is unclear, ask; do not guess.
- tests/test_client_checks.py is the client's own check. Never change it. Make it pass.
- Write a test for every change you make, in tests/. Write the test first and see it fail.
- Run `uv run pytest -q` after each change. Stop and report if a test fails twice.
- Use only the Python standard library. Do not add packages.
- Keep changes small. Do not rename, move or reformat code that the task does not need.
- When you finish, list the files you changed and why, in plain short sentences.
