# Delivery Flow

## End-to-end flow

`Goal -> Agent work -> Feature branch -> Pull request -> GitHub Actions -> Quality gate -> Human approval -> Merge`

## Branch naming

- Application and feature work: `feature/<short-description>`
- Testing improvements: `test/<short-description>`
- CI and pipeline work: `ci/<short-description>`
- Defect corrections: `fix/<short-description>`
- Documentation-only planning: `docs/<short-description>` only when it does not belong under another change type

The `main` branch receives changes only through reviewed pull requests.

No implementation change is published directly to `main`.

## Pull request workflow

1. Create the feature branch from `main`.
2. Add a small implementation or documentation change.
3. Run local tests and inspect the diff.
4. Push the branch and open a pull request to `main`.
5. GitHub Actions runs automatically.
6. Required status checks must pass.
7. A human reviews the diff and approves the pull request.
8. Merge through GitHub using a controlled merge strategy.

Direct pushes to `main` are not the normal delivery path.

## Automated execution

The CI workflow should:

1. Check out the repository.
2. Set up the selected Python version.
3. Install `pytest` and declared dependencies.
4. Run `pytest`.
5. Start or import the CLI as a smoke check if that is useful.
6. Publish a successful or failed status check to the pull request.

The workflow may be minimal; no deployment stage is required.

## Checks versus repository rules

GitHub Actions status checks are CI execution results. Repository rulesets or branch protection use those check names to prevent merging.

Both are required for the demonstration:

- A CI check exists and reports the test result.
- Repository merge rules require the CI check and human approval.
- The rules must block merge for a failing check.

Repository permissions and ruleset configuration remain dependent on GitHub account access.

## Failure handling

1. Introduce or encounter a deliberately failing change.
2. CI records the failure.
3. Repository rules block merge.
4. QA/Repair receives the failure and CI logs.
5. The agent diagnoses and implements a minimal correction.
6. A new commit or subsequent PR run updates the status.
7. Passing checks return the change to human review.

No manual bypass is allowed. No fabricated passing result is recorded.

## Agent-driven repair evidence

For the bonus outcome, preserve:

- The failing commit or test change.
- CI logs showing the failure.
- Agent diagnosis or prompt/output evidence.
- The correction commit or PR.
- Passing CI evidence.
- A repository review showing that the agent, not the human, authored the correction.

## Evidence collection

Capture:

- Feature branch and commit history.
- Pull request links or screenshots.
- GitHub Actions run links or logs.
- Required-check configuration.
- Deliberately failing PR evidence.
- Passing repair PR evidence.
- Human approval evidence.
- Final merge evidence.
- Three-line retrospective.
