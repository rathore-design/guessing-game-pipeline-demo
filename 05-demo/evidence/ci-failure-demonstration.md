# CI Failure and Agent Repair Evidence

## Agent prompt and decision

**Role performed:** QA/Repair Agent.

**Human-directed objective:** On a separate branch from the tested feature branch, introduce one small reversible defect that makes an existing meaningful test fail; preserve all tests, demonstrate the required CI check blocking merge, then diagnose and correct the defect without a human-authored code fix.

**Agent decision:** Invert the `higher`/`lower` hint mapping in `evaluate_guess` in `02-application/src/app/game.py`. This is a one-condition reversible logic defect and targets existing assertions without changing tests.

## Local failure evidence

- Branch: `fix/ci-failure-demonstration`
- Defect commit: `d8b4c0ab12ef009f3d2f7791fc00cf433cacee56`.
- Test command: `PYTHONPATH=02-application/src .venv/bin/python -m pytest 03-tests -v`
- Result: **4 failed, 21 passed**.
- Failing existing tests:
  - `03-tests/integration/test_cli.py::test_complete_losing_game`
  - `03-tests/unit/test_game.py::test_guess_too_low_returns_higher_hint`
  - `03-tests/unit/test_game.py::test_guess_too_high_returns_lower_hint`
  - `03-tests/unit/test_game.py::test_losing_after_ten_incorrect_guesses`
- Representative failure: for secret `50` and guess `49`, the game returned `Hint.LOWER`; expected `Hint.HIGHER`.
- Captured output: `05-demo/evidence/ci-failure-demonstration/local-failure.log` (the workspace path is redacted; test output and failure details are unchanged).

No tests were disabled, skipped or weakened. GitHub failure and merge-block evidence follows below.

## GitHub failure and merge blocking

- Demonstration PR #2: https://github.com/rathore-design/guessing-game-pipeline-demo/pull/2
- Source: `fix/ci-failure-demonstration`; target: `main`.
- PR remains open and unmerged.
- Push-triggered failed run #48774155462: https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774155462
- PR-triggered failed run #48774193510: https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774193510
- Required job `quality` failed in the pytest step; CI logs show **4 failed, 21 passed**. Compilation and dependency installation passed; the later CLI step was skipped because tests failed.
- GitHub PR metadata at the failure state reports `mergeStateStatus: BLOCKED`, `reviewDecision: REVIEW_REQUIRED`, and `mergedAt: null`.
- Main protection metadata confirms `quality` is required, one approval is required, administrator enforcement is enabled, and force pushes/deletion are disabled.
- Captured actual artifacts: `failure-run.json`, `github-actions-failure.log`, `blocked-pr.json`, `main-protection.json`, `ci-failure-pr-2.png`, and `ci-failure-run-48774193510.png`.

## QA/Repair diagnosis

The PR-run logs show the comparisons return the opposite hint: a guess of 49 for secret 50 yields `LOWER`, and a guess of 51 yields `HIGHER`. The defect is the inverted mapping in `evaluate_guess`, not the test suite or CI configuration.

**Correction:** Restore `HIGHER` for guesses below the secret and `LOWER` for guesses above it. Tests remain unchanged.

- Local repair test command: `PYTHONPATH=02-application/src .venv/bin/python -m pytest 03-tests -v`
- Local repair result: **25 passed in 0.03s**.
- Captured local output: `local-repair-pass.log`.
- Corrective commit: `ffd52f85db2b723dd6c4fa43d43002dbf1cef28c`.
- Push-triggered successful run #48774989808: https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774989808
- PR-triggered successful run #48774999347: https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774999347
- The `quality` job passed all steps on the corrective commit; GitHub logs report **25 passed in 0.09s**.
- Captured actual artifacts: `repair-run.json`, `github-actions-repair.log`, `ci-repair-run-48774999347.png`, and `ci-repair-pr-2.png`.
- The action runtime again emitted a Node.js `DEP0040` `punycode` deprecation warning; it did not fail the check.
- PR #2 remains open and unmerged. After repair, `quality` is passing; merge remains blocked pending required human approval.
