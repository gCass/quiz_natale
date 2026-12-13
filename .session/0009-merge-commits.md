# 0009 — Merge commits for pull requests that bring `master` in

_Date: 2026-12-13 · Status: accepted_

## 1. Do not squash a merge from `master`

**Problem.** Pull requests to `game-settings/carbo-viaggio` were squash-merged, like those to
`master`. When one of them contained a merge from `master`, the squash kept the changes but
dropped the link to `master`, so the next merge from `master` replayed the same changes and
conflicted in `SPECS.md`, `CLAUDE.md` and the pages (#11, then #15).

**Decision.** A pull request to the friends' branch that contains a merge from `master` is
merged with a merge commit (`gh pr merge --merge`). Other pull requests are still squashed.
Pull requests to `master` do not change.

**Why.** Agreed with the user; git then knows which `master` commits are already in the
branch, and later merges from `master` bring only new changes.
