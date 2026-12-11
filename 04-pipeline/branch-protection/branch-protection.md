# Branch Protection Plan

## Integration branch

- `main` is the protected integration branch.
- Direct pushes are not the normal delivery path.
- Changes reach `main` only through a pull request.
- A repository ruleset or branch protection rule requires an approved pull request.
- The repository rule requires the selected CI status check to pass.
- A failing CI run blocks merge.
- Human approval is required before merge.

## Branch naming

- `feature/*`: application and feature development
- `test/*`: testing improvements
- `ci/*`: pipeline changes
- `fix/*`: defect corrections

## Screenshot rule

`00-requirements/original-brief/` is excluded from Git and must never be published. Extracted Markdown requirements may be committed.

## Active configuration

Protection is active on `main` for `rathore-design/guessing-game-pipeline-demo`:

- Require pull requests before merging.
- Require one approving human review; dismiss stale approvals after new commits.
- Require the GitHub Actions status check `quality`.
- Require the branch to be up to date with `main`.
- Enforce rules for administrators.
- Disable force pushes.
- Disable branch deletion.

GitHub Actions reports whether `quality` passed; branch protection independently
enforces that check and the review requirement at merge time. GitHub API
verification confirmed the configuration. Both open PRs currently report
`REVIEW_REQUIRED` and `BLOCKED`; neither has been merged.

## Obtaining an eligible approval for PR #1

PR #1 was opened by `rathore-design`. The required approval must come from a
different human GitHub account with repository write access (write, maintain,
or admin permission); the PR author cannot approve their own change.

1. Confirm the reviewer has repository write access and is not `rathore-design`.
2. Ask them to open
   https://github.com/rathore-design/guessing-game-pipeline-demo/pull/1,
   review the diff and conversation, and confirm the `quality` check is green.
3. In GitHub, choose **Review changes** → **Approve** → **Submit review**.
   The review must be submitted after the last PR update because stale
   approvals are dismissed when new commits are pushed.
4. Verify GitHub reports an approving review and that `quality` remains
   successful and the branch remains up to date. The merge state should then
   become eligible, subject to all required checks.

No reviewer was added or approval requested as part of this preparation.

## Verification evidence

- Active settings are also captured in
  `05-demo/evidence/ci-failure-demonstration/main-protection.json`.
- PR #1: https://github.com/rathore-design/guessing-game-pipeline-demo/pull/1;
  passing PR check run #48773563379.
- PR #2: https://github.com/rathore-design/guessing-game-pipeline-demo/pull/2;
  failure run #48774193510 and passing repair run #48774999347.
- Current `main` SHA: `f1b309cf9dd24ac65f8482c8ca59d467034636a9`.