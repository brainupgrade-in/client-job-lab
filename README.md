# Client job lab (Learning Agentic AI, Module 3)

A small client's support-ticket tool, and three jobs from that client. You do them the
way a real freelance or business job runs:

1. **Read the job and write a spec** (Lab 3.1): `jobs/3.1-job-post.md` → `spec.md`
2. **Build it with a coding agent, test it, open a pull request** (Lab 3.2)
3. **Fix the client's bugs, with a test for each one** (Lab 3.3): `jobs/3.3-bug-report.md`

Everything is installed. The tool itself needs no API key: the AI model's replies are saved in
`data/model_replies.json`. The coding agent (OpenCode) uses the class AI model with your own
key, saved as the Codespaces secret `CLASS_LLM_KEY` (see assignment 3.1).

## Files

| File | What it is |
|---|---|
| `triage.py` | The client's code. Reads the AI model's reply for each ticket and sets a tag and a priority |
| `data/tickets.json` | 30 support tickets |
| `data/model_replies.json` | What the AI model replied for each ticket |
| `data/tagged_sample.json` | Tickets with their tag and priority, ready for the report |
| `tests/test_client_checks.py` | The client's checks for the report (Lab 3.2). Do not change it |
| `spec.md` | Your spec. Fill it in during Lab 3.1 |
| `AGENTS.md` | Rules the coding agent reads before it starts |

## Commands

```bash
uv run pytest -q        # run all tests
uv run triage.py        # tag all tickets -> output/tagged.json
opencode                # start the coding agent (Ctrl+C to quit)
```

## Words used in this module

- **Spec**: a short, written agreement on what you will build and how the client checks it.
- **Acceptance check**: a test the client runs to decide the job is done.
- **Branch**: your own copy of the code inside the repo, where you work without changing main.
- **Pull request (PR)**: a request to add your branch's changes. A reviewer reads it first.
- **Fork**: your own copy of someone else's repo on GitHub, so you can push to it.
- **Model output**: the text an AI model sends back. It can be in a slightly different
  format each time, so your code must check it.
