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

That result alone does not prevent merging. GitHub repository branch protection or a ruleset must separately require the `quality` status check and required human approval for `main`. Those repository rules have not yet been configured.

Before configuring the rules, verify the exact `quality` check name from an actual pull-request run.