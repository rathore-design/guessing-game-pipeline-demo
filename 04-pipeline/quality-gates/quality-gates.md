# Automated Quality Gates

## GitHub Actions CI

Workflow: `.github/workflows/ci.yml`

Triggers:

- Pull requests targeting `main`.
- Pushes to `main`, `feature/**`, `test/**`, `ci/**` and `fix/**`.

The workflow has one stable job/check name: `quality`. It:

1. Sets up Python 3.12.
2. Installs the dependencies in `02-application/requirements.txt`.
3. Compiles the application modules.
4. Runs the complete unit and integration pytest suite.
5. Starts the CLI with empty stdin to verify startup and clean EOF handling without an interactive prompt.

Any failed step fails the `quality` job. No credentials or secrets are required by the workflow, and it does not print repository secrets.

## CI result versus merge enforcement

GitHub Actions runs checks and reports pass/fail results. A failed test therefore produces a failed `quality` check.

That result alone does not prevent merging. Branch protection on `main`
separately requires the `quality` status check and one human approval, applies
to administrators, and requires branches to be up to date. Force pushes and
branch deletion are disabled. GitHub API verification confirmed these active
settings; see
`04-pipeline/branch-protection/branch-protection.md`.

The deliberate defect caused the PR check to fail (4 failed, 21 passed) and
GitHub reported the PR blocked. After the logic repair, the required check
passed with all 25 tests. Current open-PR check results and run evidence are
recorded in `05-demo/evidence/ci-failure-demonstration.md`.