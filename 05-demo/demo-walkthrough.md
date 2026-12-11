# Demonstration Walkthrough

This walkthrough uses the repository's current evidence. PR #1 and PR #2 are
intentionally left open and unmerged; the application is not yet on `main`.

1. **Show the goal and design.** Read the approved requirements in
   `00-requirements/extracted-requirements/challenge-requirements.md` and the
   module boundaries in `01-planning/architecture/solution-architecture.md`.
   The roles in `01-planning/agent-design/agent-workflow.md` are logical roles
   performed in Copilot sessions, not independently deployed agents.
2. **Run the game.** From the repository root, activate the virtual environment
   and run `PYTHONPATH=02-application/src python -m app`. Try a guess below the
   secret, above it, and the correct guess; invalid input should not consume an
   attempt.
3. **Show automated coverage.** Run
   `PYTHONPATH=02-application/src python -m pytest 03-tests`. The verified
   result is 25 passed. The GitHub Actions workflow also compiles the app and
   runs a non-interactive EOF startup check in its `quality` job.
4. **Show the controlled delivery path.** Open [PR #1](https://github.com/rathore-design/guessing-game-pipeline-demo/pull/1)
   and its passing `quality` result (run
   [#48773563379](https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48773563379)).
   Point out that `main` separately requires the check and one human approval.
5. **Show failure detection.** In [PR #2](https://github.com/rathore-design/guessing-game-pipeline-demo/pull/2),
   inspect the historical failed check
   [#48774193510](https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774193510):
   the intentional hint inversion caused 4 failures while 21 tests passed.
   The saved PR and Actions screenshots are under `05-demo/screenshots/`.
6. **Show agent-driven repair.** Explain that the QA/Repair Agent inspected
   the actual CI logs, restored the comparison mapping, and left the tests
   unchanged. The corrective commit is
   `ffd52f85db2b723dd6c4fa43d43002dbf1cef28c`; the repair run
   [#48774999347](https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48774999347)
   passed all 25 tests. Detailed logs and captured metadata are in
   `05-demo/evidence/ci-failure-demonstration/`.
7. **State the remaining gate.** Both PRs are still open, blocked pending
   human approval, and `main` remains at
   `f1b309cf9dd24ac65f8482c8ca59d467034636a9`. Do not describe the project as
   fully delivered until the required review and merge flow is completed.
