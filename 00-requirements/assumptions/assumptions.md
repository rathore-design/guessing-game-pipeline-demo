# Approved implementation assumptions

These decisions are **not original challenge requirements**. They were approved
for implementation; current state and remaining evidence gaps are noted below.

| ID | Decision | Status |
| --- | --- | --- |
| AS-01 | Use Python for the game and pytest for tests. | Approved and implemented |
| AS-02 | Use a CLI; no web framework is needed. | Approved and implemented |
| AS-03 | Secret range 1–100 with a maximum of 10 valid guesses. | Approved and implemented |
| AS-04 | Use GitHub Actions and require checks through repository branch protection. | Approved and configured |
| AS-05 | Preserve genuine prompts/decisions where available, outputs, and PR/check evidence. | Approved; evidence captured, but earlier prompts are not fully archived |
| AS-06 | Demonstrate a deliberate failure on a separate branch, then repair it without changing tests. | Approved and demonstrated |

## Decisions settled

- Interface: Python CLI.
- Secret range and limit: inclusive 1–100, at most 10 valid guesses.
- Testing and CI: pytest and GitHub Actions.
- Delivery: feature branches, pull requests, required `quality` check, and human approval.
- Repository: public GitHub repository `rathore-design/guessing-game-pipeline-demo`.
- Main protection: configured and verified; details are in
  `04-pipeline/branch-protection/branch-protection.md`.

The remaining completion gaps are that neither PR has been merged and complete
prompt-level evidence for the earlier milestones is not archived in the
repository.
