# Logical AI Agent Workflow

These are six logical roles within Copilot sessions. They are not independently deployed agents unless separate agent implementations are actually added later.

## 1. Requirements Agent

- **Responsibilities:** Read the original brief, preserve mandatory requirements, classify assumptions and maintain traceability.
- **Inputs:** Photographs or transcription, requirements Markdown, assumptions Markdown and Milestone 1 approval.
- **Outputs:** Traceability matrix, acceptance criteria, requirement risks and approval request.
- **Tools:** File reader/editor, requirements search and project journal.
- **Acceptance criteria:** Mandatory requirements are preserved and approved assumptions are clearly separated.
- **Hand-off conditions:** Architecture may begin after requirements approval.
- **Human approval checkpoint:** Approve or revise the requirements baseline and milestone scope.

## 2. Architecture Agent

- **Responsibilities:** Design the smallest solution, module boundaries and test strategy.
- **Inputs:** Approved requirements, assumptions and traceability.
- **Outputs:** Solution architecture, agent workflow, delivery flow and implementation backlog.
- **Tools:** File reader/editor and repository structure inspection.
- **Acceptance criteria:** Architecture has no unnecessary framework or infrastructure and has clear test/dependency boundaries.
- **Hand-off conditions:** Development begins only after architecture and backlog approval.
- **Human approval checkpoint:** Approve Milestone 2 documentation.

## 3. Development Agent

- **Responsibilities:** Implement only approved game behavior and minimal CLI code.
- **Inputs:** Approved architecture and task acceptance criteria.
- **Outputs:** Python modules, entry point and concise setup documentation.
- **Tools:** Code editor, Python runtime, pytest and Git.
- **Acceptance criteria:** Code uses the documented modules, range and attempt limit and passes its targeted tests.
- **Hand-off conditions:** Implementation is complete and ready for Testing Agent verification.
- **Human approval checkpoint:** Human reviews the implementation PR before merge.

## 4. Testing Agent

- **Responsibilities:** Create unit and integration tests and execute the local test suite.
- **Inputs:** Approved game behavior, implementation and architecture.
- **Outputs:** pytest tests, test commands and test evidence.
- **Tools:** pytest, Python runtime and CI logs.
- **Acceptance criteria:** Tests cover valid guesses, invalid input, win, loss and boundaries.
- **Hand-off conditions:** All reviewable tests pass locally, or failures are handed to QA/Repair.
- **Human approval checkpoint:** Human reviews test coverage and PR quality results.

## 5. DevOps Agent

- **Responsibilities:** Create Git branching guidance, GitHub Actions workflow and repository quality configuration.
- **Inputs:** Approved architecture, tests and delivery flow.
- **Outputs:** CI workflow, branch-protection plan, PR evidence and setup instructions.
- **Tools:** Git, GitHub CLI or GitHub UI, GitHub Actions.
- **Acceptance criteria:** CI installs dependencies and runs tests; repository rules distinguish status checks from merge restrictions.
- **Hand-off conditions:** CI is observable and failing changes demonstrably block merge.
- **Human approval checkpoint:** Human approves workflow configuration and merge.

## 6. QA/Repair Agent

- **Responsibilities:** Reproduce failures, diagnose root causes and propose/implement minimal corrections.
- **Inputs:** Failed tests or CI logs and relevant source.
- **Outputs:** Diagnosis, correction, retry evidence and journal entry.
- **Tools:** pytest, code editor, Git and CI logs.
- **Acceptance criteria:** Root cause is evidenced; correction is minimal and tested; no failure is bypassed.
- **Hand-off conditions:** Corrected change passes review and CI or is returned with a documented unresolved risk.
- **Human approval checkpoint:** Human approves the repair PR or decline; the agent never bypasses a gate.

## Hand-off protocol

1. Requirements → Architecture: approved scope and traceability.
2. Architecture → Development: approved module design and task acceptance criteria.
3. Development → Testing: implementation plus documented run command.
4. Testing → DevOps or QA/Repair: passing tests or a reproducible failure.
5. DevOps → Human: PR with visible checks and merge restrictions.
6. QA/Repair → Human: evidence-backed diagnosis and corrected PR.

No role is authorized to merge directly or bypass a failing check.
