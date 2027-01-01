# Plan: take shfmt 3.15.0 without breaking the older shfmt

**Traces to:** [#390](https://github.com/uFawkes/uFawkesPipe/pull/390), the pre-commit hook updates.

## Problem

shfmt 3.15.0 indents the body of a `|| {` block one level deeper when the command before it
runs over several lines. `reusable-lint.yml` still runs shfmt 3.8.0, which wants the old
indentation. No indentation of that form satisfies both.

## Change

Write the five affected blocks, in `scripts/bootstrap-secrets.sh` and
`images/ci/entrypoints/pipe-ci`, as `if ! var=$(...); then ... fi`. Both versions accept that
form. What runs on success and on failure is the same as before.

## Verification Strategy

| Criterion | Evidence |
| --- | --- |
| The new hook passes | `pre-commit run --all-files` in CI (`Lint & Format`, `Validate`) |
| The shared lint workflow still passes | `shfmt` 3.8.0 `-d` with the flags of `reusable-lint.yml` reports no difference |
| A failed command still takes the error branch | Both scripts pass `bash -n`; each rewritten block returns the same code as before |
| The CI image still builds | `Build ufawkes-ci image` on the pull request |
