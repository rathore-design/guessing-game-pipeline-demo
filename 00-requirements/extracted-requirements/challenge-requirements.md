# Engineering Challenge #1: Agentic Flow & Pipeline

**Status:** Requirements baseline v1.0  
**Source of truth:** Eight supplied photographs (`1000147534.jpg` to `1000147541.jpg`)  
**Transcription approach:** Structured, faithful paraphrase of the brief. Consult the photographs for exact wording.  
**Scope:** Requirements only; implementation decisions belong in planning/assumptions.

## 1. Challenge purpose

Use AI agents to build a small application **and** an automated delivery pipeline that protects it. The focus is orchestrating agents, establishing engineering guardrails, and delivering working software through automation. The human sets goals, steers and approves.

The brief associates the challenge with four Engineering North Stars: **NS1 Engineer with AI**, **NS3 Pipeline Delivery**, **NS4 Continuous Quality**, and **NS8 Eliminate Operational Work**.

## 2. Objective 1: Agentic engineering

Establish an AI-agent workflow able to:

- **REQ-A01** Understand requirements.
- **REQ-A02** Plan and implement the solution.
- **REQ-A03** Create and modify code.
- **REQ-A04** Respond to feedback and test failures.
- **REQ-A05** Prepare changes for human approval.

The participant chooses the agents, their responsibilities, tools and hand-offs.

## 3. Objective 2: Automated delivery and quality

Have agents establish:

- **REQ-D01** A Git repository and branching strategy.
- **REQ-D02** A GitHub Actions continuous integration pipeline.
- **REQ-D03** An automated test harness.
- **REQ-D04** Pull requests and quality checks.
- **REQ-D05** Automated controls that prevent failing changes from merging.

**Desired outcome:** Demonstrate end-to-end delivery with minimal manual engineering intervention.

## 4. Application requirements

Build a **number-guessing game**:

- **REQ-G01** The application generates a secret number.
- **REQ-G02** Players submit guesses and receive hints.
- **REQ-G03** The game continues until the player wins or loses.

**Constraint:** Keep the application small; concentrate effort on the engineering workflow.

## 5. Delivery flow

- **REQ-F01** Demonstrate the sequence: goal → AI agents → feature branch → pull request → automated QA.
- **REQ-F02** If tests pass, approve and merge into `main`.
- **REQ-F03** If tests fail, block the merge, return to agents, fix and retry.
- **REQ-F04** Demonstrate that the pipeline enforces quality rather than relying on someone remembering to check.

## 6. Ground rules and tools

- **REQ-C01** Follow good coding practices.
- **REQ-C02** Use your own work.
- **REQ-C03** Never commit secrets or credentials.

The brief lists a GitHub account, AI coding assistant, Git, code editor and a language runtime of the participant's choice. It does **not** mandate Python, Flask, Docker, a specific UI, a numeric range, or a fixed number of attempts.

## 7. Definition of done: required evidence

- **REQ-E01 Agentic delivery:** Show agents created the game, tests and pipeline from human goals.
- **REQ-E02 Controlled change:** Show Git history tracing feature branch → pull request → `main`.
- **REQ-E03 Quality enforcement:** Demonstrate a deliberately failing change blocked by the pipeline.
- **REQ-E04 Reflection:** Provide a three-line retrospective: what worked, what did not, what to improve.

### Bonus

- **REQ-B01** Show agents identifying and correcting a failed pipeline run **without the human manually writing the fix**.

## 8. Assessment guidance

The assessment contrasts:

| Capability | Getting there | Strong outcome |
| --- | --- | --- |
| Agent autonomy | Human wrote much of the code | Agents delivered; human directed and approved |
| Delivery flow | Changes pushed directly to `main` | Branch, PR, quality checks and controlled merge |
| Automated QA | Tests exist | Pipeline detects a real failure and prevents merging |

The brief emphasises learning how these pieces work together, not perfection.

## 9. Traceability and evidence plan (our organisational addition)

| Requirement group | Planned evidence location |
| --- | --- |
| REQ-A | `01-planning/agent-design/`, `05-demo/evidence/` |
| REQ-D, REQ-F | `04-pipeline/`, GitHub PR/check history |
| REQ-G | `02-application/`, `03-tests/` |
| REQ-C | `.gitignore`, repository review |
| REQ-E, REQ-B | `05-demo/evidence/`, `05-demo/retrospective/` |

**Note:** This table is our evidence mapping, not an additional demand from the original brief.
