# Branch Protection Plan

## Integration branch

- `main` is the protected integration branch.
- Direct pushes are not the normal delivery path.
- Changes reach `main` only through a pull request.
- A repository ruleset or branch protection rule requires an approved pull request.
- The repository rule requires the selected CI status check to pass.
- A failing CI run blocks merge.
- Human approval is required before merge.

## Proposed repository rules

For the public repository:

- Require a pull request before merging.
- Require at least one human approval.
- Require the GitHub Actions CI status check named in the workflow.
- Require branches to be up to date when supported by the repository settings.
- Dismiss stale approvals after new commits.
- Prevent force pushes to `main`.
- Prevent deletion of `main`.
- Do not add bypass permissions unless an administrator deliberately records an exceptional action.

GitHub Actions status checks prove that automation ran. Branch protection or repository rules enforce merge restrictions. The status check and merge rule are separate controls.

## CI status check

The GitHub Actions workflow defines a stable job/check name, `quality`. The workflow runs tests, compilation and a non-interactive CLI startup check. A failed step marks this check as failed.

Branch protection does not come from the workflow YAML. Configure a repository ruleset or branch-protection rule for `main` to require:

- A pull request before merging.
- Human approval.
- The `quality` status check.

Verify the exact check name shown by an actual pull-request run before selecting it as a required check. These repository settings have not been configured.

## Branch naming

- `feature/*`: application and feature development
- `test/*`: testing improvements
- `ci/*`: pipeline changes
- `fix/*`: defect corrections

## Screenshot rule

`00-requirements/original-brief/` is excluded from Git and must never be published. Extracted Markdown requirements may be committed.

## Applied configuration

Protection is active on `main` for repository `rathore-design/guessing-game-pipeline-demo`:

- Require pull requests before merging.
- Require one approving human review; dismiss stale approvals after new commits.
- Require the GitHub Actions status check `quality`.
- Require the branch to be up to date with `main`.
- Apply rules to administrators (`enforce_admins` enabled).
- Disable force pushes.
- Disable branch deletion.

The PR review and `quality` check are separately enforced controls. GitHub API verification confirmed the settings are active.

## Verification evidence

- Pull request #1: https://github.com/rathore-design/guessing-game-pipeline-demo/pull/1
- PR decision: `REVIEW_REQUIRED`; merge state: `BLOCKED` until review.
- PR-triggered CI run #48773449847: https://github.com/rathore-design/guessing-game-pipeline-demo/actions/runs/48773449847
- The `quality` job passed; pytest reported 25 passed.
- No merge was performed.