# Agentic Guessing Game Pipeline Demo

A minimal Python command-line number-guessing game used to demonstrate an
AI-assisted engineering workflow, automated tests, GitHub Actions, pull
requests, and enforced quality gates.

## Architecture

- `02-application/src/app/game.py` contains the game rules, secret generation,
  and guess evaluation.
- `02-application/src/app/cli.py` handles terminal input, validation, and
  output; it delegates game decisions to the logic module.
- `02-application/src/app/__main__.py` provides the `python -m app` entry point.
- `03-tests/` contains deterministic pytest unit and CLI integration tests.
- `.github/workflows/ci.yml` runs the stable `quality` job on pull requests to
  `main` and pushes to supported branches.

The game chooses an integer from 1 through 100. Players get up to 10 valid
guesses; invalid input does not use an attempt. The game reports whether the
secret is higher or lower, then ends with a win or loss.

## Requirements

Python 3.12 or later and `venv`/`pip`. The application uses only Python's
standard library. `pytest` is installed for tests.

## Setup

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r 02-application/requirements.txt
```

## Run

From the repository root:

```bash
PYTHONPATH=02-application/src python -m app
```

## Test

Run the complete unit and integration suite from the repository root:

```bash
PYTHONPATH=02-application/src python -m pytest 03-tests
```

The suite uses deterministic inputs and covers valid and invalid guesses,
boundaries, attempts, win/loss outcomes, and CLI EOF behavior. CI additionally
compiles the application and starts the CLI with empty stdin.

## Delivery and demonstration

Changes use feature branches and pull requests. The `main` branch requires a
pull request, one approving review, an up-to-date branch, and the passing
`quality` status check; administrators are covered, and force pushes and
deletion are disabled. GitHub Actions reports check results, while repository
branch protection enforces the merge restrictions.

The original challenge screenshots in `00-requirements/original-brief/` are
kept local and excluded from Git. Extracted Markdown requirements are
version-controlled.

See [the demonstration walkthrough](05-demo/demo-walkthrough.md), [final
requirements traceability](06-docs/final-requirements-traceability.md), and
[the failure/repair evidence](05-demo/evidence/ci-failure-demonstration.md).

**Current delivery status:** PR #1 and PR #2 are open and unmerged by
instruction. The application and CI checks pass, but the required
feature-branch-to-`main` merge evidence is not complete.