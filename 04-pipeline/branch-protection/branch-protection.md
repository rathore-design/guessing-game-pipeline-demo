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

## Branch naming

- `feature/*`: application and feature development
- `test/*`: testing improvements
- `ci/*`: pipeline changes
- `fix/*`: defect corrections

## Screenshot rule

`00-requirements/original-brief/` is excluded from Git and must never be published. Extracted Markdown requirements may be committed.

## Configuration status

GitHub repository and ruleset configuration has not been created. It requires explicit remote creation approval and repository administration permissions.