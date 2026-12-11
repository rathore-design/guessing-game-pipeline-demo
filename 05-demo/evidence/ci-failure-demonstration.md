# CI Failure and Agent Repair Evidence

## Agent prompt and decision

**Role performed:** QA/Repair Agent.

**Human-directed objective:** On a separate branch from the tested feature branch, introduce one small reversible defect that makes an existing meaningful test fail; preserve all tests, demonstrate the required CI check blocking merge, then diagnose and correct the defect without a human-authored code fix.

**Agent decision:** Invert the `higher`/`lower` hint mapping in `evaluate_guess` in `02-application/src/app/game.py`. This is a one-condition reversible logic defect and targets existing assertions without changing tests.

## Local failure evidence

- Branch: `fix/ci-failure-demonstration`
- Defect commit: pending.
- Test command: `PYTHONPATH=02-application/src .venv/bin/python -m pytest 03-tests -v`
- Result: **4 failed, 21 passed**.
- Failing existing tests:
  - `03-tests/integration/test_cli.py::test_complete_losing_game`
  - `03-tests/unit/test_game.py::test_guess_too_low_returns_higher_hint`
  - `03-tests/unit/test_game.py::test_guess_too_high_returns_lower_hint`
  - `03-tests/unit/test_game.py::test_losing_after_ten_incorrect_guesses`
- Representative failure: for secret `50` and guess `49`, the game returned `Hint.LOWER`; expected `Hint.HIGHER`.
- Captured output: `05-demo/evidence/ci-failure-demonstration/local-failure.log` (the workspace path is redacted; test output and failure details are unchanged).

No tests were disabled, skipped or weakened. The GitHub Actions run and merge-block evidence will be added only after they are observed.
