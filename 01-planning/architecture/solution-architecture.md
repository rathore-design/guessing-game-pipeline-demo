# Minimal Solution Architecture

## Purpose

Build the smallest maintainable Python CLI that demonstrates a 1–100 number-guessing game while keeping the implementation small and the engineering workflow prominent.

## Runtime flow

`python -m app` starts the CLI, creates a secret number, reads guesses, evaluates each guess and reports high/low/correct or loss feedback until the game ends.

The approved application behavior is:

- Secret number: integer from 1 through 100.
- Maximum attempts: 10 incorrect or total guesses.
- Feedback: `higher`, `lower`, or `correct`.
- Win outcome: the secret is guessed within 10 attempts.
- Loss outcome: 10 guesses are used without finding the secret.

## Proposed modules

| Module | Responsibility |
|---|---|
| `02-application/src/app/game.py` | Pure game rules: secret generation, range constants, guess evaluation and win/loss state. |
| `02-application/src/app/cli.py` | Text prompts, input parsing, output formatting and command loop. |
| `02-application/src/app/__main__.py` | Package entry point and `python -m app` startup. |

No framework, database, container, web server or deployment layer is required.

## Module boundaries

### Game logic

`game.py` should expose pure or dependency-injected functions rather than reading input or printing output. The secret generator should accept a random source or injectable range behavior when practical.

Expected behavior:

- Generate an integer in the inclusive 1–100 range.
- Evaluate a guess against a secret:
  - guess below secret: `higher`
  - guess above secret: `lower`
  - guess equal to secret: `correct`
- Track remaining or completed attempts independently of terminal input/output.
- Return an explicit win/loss state.

### CLI

`cli.py` is the only module that reads stdin and writes stdout. It converts raw input to integers and delegates game decisions to `game.py`.

The CLI is responsible for:

- Prompting for a guess.
- Rejecting non-integer input.
- Rejecting integers outside 1–100.
- Reporting valid guess feedback.
- Reporting win or loss and ending the process.

Invalid input does not consume an attempt.

## Input and edge cases

| Case | Required behavior |
|---|---|
| Integer within range | Evaluate as a guess and decrement remaining attempts only after a valid guess. |
| Non-integer text | Print a validation message and prompt again. |
| Integer below 1 | Print a range validation message and prompt again. |
| Integer above 100 | Print a range validation message and prompt again. |
| Correct guess | Print correct feedback and terminate with win status. |
| Tenth incorrect guess | Print loss feedback and the secret, then terminate with loss status. |
| End-of-input/EOF | Terminate without crashing and report that the game ended. |

## Testability

- Game functions must not depend on terminal interaction.
- The CLI loop should accept injectable input and output objects or functions for testing.
- Secret generation should be injectable or patchable so tests are deterministic.
- Unit tests cover range generation, hint evaluation and attempt outcomes.
- Integration tests cover the CLI for one winning flow and one losing flow.
- `pytest` is the only test dependency.

## Execution and dependencies

- Preferred command: `cd 02-application && python -m app`
- Python standard library only for the application.
- `pytest` for tests.
- No application environment variables or secrets are required.
- Dependency declarations belong in `02-application/requirements.txt`.

## Dependency boundaries

The CLI depends on game logic. Game logic does not depend on the CLI, pytest or file-system/I/O utilities. CI invokes pytest and the CLI entry point with the source directory available.
