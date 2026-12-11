# Milestone 1: Requirements Validation and Traceability

## Status

Milestone 1 completed: requirements validation and traceability. No application code, Git configuration, GitHub configuration, or pipeline configuration was created.

## Source validation

- `00-requirements/extracted-requirements/challenge-requirements.md` contains meaningful, numbered requirements and is the structured transcription of the original eight photographs.
- `00-requirements/assumptions/assumptions.md` contains meaningful proposals and open decisions. It does not contain mandatory requirements.
- The original photograph files under `00-requirements/original-brief/` were not modified.

## Mandatory original requirements

| Requirement | Interpretation | Evidence / acceptance |
|---|---|---|
| REQ-A01-A05 | Establish an agent workflow that understands requirements, plans, implements, responds to failures and prepares changes for approval. | Planning and journal record agent roles and hand-offs; Git/PR evidence demonstrates directed agent delivery. |
| REQ-D01 | Establish Git repository and branching strategy. | Feature branch creation and merge history are visible in Git. |
| REQ-D02 | Establish a GitHub Actions CI pipeline. | A pull request run exists in GitHub Actions. |
| REQ-D03 | Establish an automated test harness. | Tests execute automatically during CI. |
| REQ-D04 | Establish pull requests and quality checks. | Pull request contains checks and requires human review. |
| REQ-D05 | Prevent failing changes from merging. | A deliberately failing change is blocked and does not reach `main`. |
| REQ-G01 | Application generates a secret number. | Automated tests prove secret generation is valid. |
| REQ-G02 | Players submit guesses and receive hints. | Automated tests prove high, low and correct feedback. |
| REQ-G03 | Game continues until win or loss. | Automated tests prove win and loss termination. |
| REQ-F01 | Demonstrate goal -> agents -> feature branch -> pull request -> QA. | Git, PR and CI evidence show the complete delivery sequence. |
| REQ-F02 | Passing tests enable approval and merge. | Passing PR checks are followed by human-approved merge. |
| REQ-F03 | Failed tests block merge and trigger agent repair/retry. | Failure evidence shows blocked merge, diagnosis and corrected retry. |
| REQ-F04 | Pipeline enforcement is visible and repeatable. | Pipeline policy blocks merge without someone manually repeating the check. |
| REQ-C01-C03 | Use good practices and do not commit secrets or credentials. | Repository review and `.gitignore` show no committed credentials or secrets. |
| REQ-E01 | Agentic delivery evidence. | Agent decisions and created artifacts are documented; evidence is not fabricated. |
| REQ-E02 | Controlled-change evidence. | Git history shows feature branch -> pull request -> `main`. |
| REQ-E03 | Quality-enforcement evidence. | PR or run history shows a deliberately failing change being blocked. |
| REQ-E04 | Three-line retrospective. | Retrospective states what worked, what did not and what to improve. |
| REQ-B01 | Bonus: agents identify and correct a failed pipeline run without a human-authored fix. | Captured agent diagnosis and resulting automated repair evidence. |

## Approved implementation assumptions

These assumptions have been approved for implementation:

| ID | Approved assumption |
|---|---|
| AS-CLI | Implement a Python command-line application. |
| AS-RANGE | Generate and accept guesses in the range 1–100. |
| AS-ATTEMPTS | End the game after 10 incorrect guesses. |
| AS-TEST | Use pytest for unit and integration tests. |
| AS-CI | Use GitHub Actions for pull-request and push automation. |
| AS-FLOW | Use a feature branch, pull request, required quality checks and human approval before merge to `main`. |

These approved assumptions do not replace or weaken mandatory requirements.

## Measurable acceptance criteria

### Milestone 1 acceptance

- Both Markdown source files are present and contain meaningful content.
- Mandatory requirements are identified and mapped to evidence.
- The approved assumptions are separated from mandatory requirements.
- A traceability matrix includes measurable acceptance criteria.
- Outstanding risks and open decisions are recorded.
- The project journal contains only work actually completed for this milestone.
- The original photographs are unchanged.
- No application code or GitHub configuration is added.

### Future implementation gates

- A clean environment can install dependencies and run the CLI using documented commands.
- Guesses in the 1–100 range return high, low or correct feedback.
- A correct guess terminates the game as a win.
- 10 incorrect guesses terminate the game as a loss.
- pytest executes unit and integration coverage for secret generation, hints and win/loss behavior.
- Pull requests automatically trigger GitHub Actions.
- A deliberate failing change produces a failed required check and is blocked from merge.
- A passing PR requires human review and merges only after required checks pass.
- Git history demonstrates feature branch -> pull request -> `main`.
- No credentials or secrets are committed or exposed in CI logs.
- The retrospective has exactly three lines: worked, did not work and improve.
- If bonus evidence is produced, agents diagnose and repair the failed pipeline run without the human manually writing the fix.

## Outstanding risks and questions

- Repository privacy/publicity is not yet decided; this affects evidence visibility and ruleset configuration.
- GitHub account permissions and whether branch protection/rulesets can be configured locally remain to be verified.
- Agent autonomy for repair should be demonstrated through captured prompts, decisions and resulting commits, not inferred claims.
- Final UI or interaction text is not specified; implementation should remain deliberately small.
- Exact test names, CI command names and coverage thresholds remain implementation decisions.
- Branch protection configuration may require GitHub repository administration rights.

## Milestone evidence

- Source file validation: both Markdown files contain meaningful content.
- Requirement baseline: 19 mandatory requirement identifiers are preserved and mapped.
- Approval record: CLI/Python, 1–100 range, 10 attempts, pytest, GitHub Actions and feature-branch delivery are documented as approved assumptions.
- Scope boundary: no application code, Git configuration or GitHub configuration was created.
- Original brief files: not modified.
