# Product Backlog

## Milestone 1: Requirements Validation and Traceability

- Status: Completed
- Responsible role: Requirements Agent
- Objective: validate the requirements sources and establish traceability for implementation.
- Completed:
  - Confirmed that both Markdown source documents contain meaningful content.
  - Preserved the mandatory original requirements.
  - Recorded the approved Python CLI, 1–100 range, 10-attempt, pytest, GitHub Actions and feature-branch assumptions.
  - Added measurable acceptance criteria and a requirement traceability matrix.
  - Left the original photographs and source requirements unchanged.
- Evidence: `01-planning/requirements-validation.md`

## Milestone 2: Architecture and Agent Workflow

- Status: Completed by this milestone
- Responsible role: Architecture Agent
- Objective: establish the minimal solution and logical agent/delivery workflow.
- Completed:
  - Defined the Python CLI module boundaries.
  - Defined game logic, CLI I/O, input validation and testability.
  - Defined six logical roles and hand-offs.
  - Defined feature-branch, PR, CI, repository-rule and human-approval flow.
  - Expanded the implementation backlog below.
- Evidence: architecture and workflow documents listed in this section.

## Planned implementation tasks

### M3: Git repository and branching

- **Requirement references:** REQ-D01, REQ-F01, REQ-E02.
- **Approved screenshot decision:** The original engineering challenge screenshots under `00-requirements/original-brief/` must remain local and must never be published to GitHub.
- **Task:** Establish or confirm Git repository state, exclude the original brief screenshot directory and create the feature-branch convention.
- **Acceptance criteria:**
  - `main` exists or is documented as the intended default branch.
  - A named feature branch is created only when implementation begins.
  - `.gitignore` excludes `00-requirements/original-brief/`.
  - Original JPG screenshots remain on disk and are not staged or tracked.
  - Extracted Markdown requirements remain visible to Git.
  - No screenshots are committed if any are found in repository history.
  - No repository or branch is published without separate human approval.
- **Evidence:** `.gitignore`, `git status --ignored`, `git ls-files` for the original brief, branch state and repository review.
- **Stop condition:** If any original screenshot is already committed, stop publishing and report the issue before further repository publication.

### M4: Game implementation

- **Requirement references:** REQ-A02, REQ-A03, REQ-G01-G03, REQ-C01.
- **Task:** Add pure game logic and a thin CLI entry point for 1–100, 10 attempts and high/low/correct feedback.
- **Acceptance criteria:** secret generation, valid guesses, invalid input, win and loss behavior meet the architecture.
- **Evidence:** source diff, CLI smoke run and Development Agent hand-off record.

### M5: Automated testing

- **Requirement references:** REQ-D03, REQ-G01-G03, REQ-F04.
- **Task:** Add pytest unit and integration tests for boundaries, invalid input, wins and losses.
- **Acceptance criteria:** targeted tests pass locally and CI can execute the suite through one command.
- **Evidence:** pytest output and test source diff.

### M6: GitHub Actions CI

- **Requirement references:** REQ-D02, REQ-D04, REQ-F01-F04.
- **Task:** Add a minimal GitHub Actions workflow that installs dependencies and runs pytest plus a CLI smoke check.
- **Acceptance criteria:** a PR triggers CI and exposes a single observable pass/fail status.
- **Evidence:** workflow source and GitHub Actions run.

### M7: Branch protection and pull requests

- **Requirement references:** REQ-D04-D05, REQ-F02-F04, REQ-E02-E03.
- **Task:** Open a PR and configure required status checks and human approval.
- **Acceptance criteria:** merge is unavailable until required checks pass and the PR is approved.
- **Evidence:** PR view, ruleset/branch-protection view and merge evidence.

### M8: Deliberate failure and repair

- **Requirement references:** REQ-D05, REQ-F03, REQ-E03, REQ-B01.
- **Task:** Introduce a separate deliberately failing change, demonstrate blocked merge and perform/attempt agent repair.
- **Acceptance criteria:** CI fails, repository rules prevent merge, diagnosis and correction are evidenced, and corrected CI passes.
- **Evidence:** failing PR/run, agent diagnosis, repair commit/PR and passing retry.

### M9: Final verification and retrospective

- **Requirement references:** REQ-E01-E04.
- **Task:** Verify the final game, pipeline, Git history and evidence package.
- **Acceptance criteria:** all mandatory evidence exists and is not fabricated; retrospective has exactly three lines.
- **Evidence:** final PR, merged `main`, CI run, retrospective and final demo inventory.