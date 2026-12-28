# Plan: name uFawkesPipe under the uFawkes org

The repo moved from `paruff` to `uFawkes` on 2026-12-22. GitHub redirects git
and the API, but not a reusable workflow call: a workflow that calls
`paruff/uFawkesPipe/...` fails to start with "workflow was not found". Five
suite repos, this one included, have no working CI until their calls change.

This repo goes first. The other repos run its `shift-left-parity` hook, which
only recognised the old owner, so changing a call without this fix fails their
required Pre-flight check.

## Change

- The parity check, `doctor.sh`, `shift-left.sh` and `suite-bump.sh` accept
  both owners. `suite-bump.sh` rewrites an old call to the new owner.
- This repo's own calls name `uFawkes`, at the same pinned commit (v3.1.0).
- The signing workflows expect a certificate that names `uFawkes`. A signature
  made now can't name the old owner, so the default no longer accepts it. The
  README command accepts both, for images signed before the move.
- `ufawkes-ci` is published to `ghcr.io/ufawkes` from now on, with the repo's own
  token (uFawkesAI#386 q1, option 2). Images already at `ghcr.io/paruff` stay
  there. The preflight workflow and `pipe-ci release-match` accept both.

## Rollout

Release this as v3.1.2. Each other repo then changes its calls and its
pre-commit `rev` to v3.1.2 in one PR.

A repo's `ci-image` pin can move only after the new package is public and the repo
calls a Pipe release that accepts the new address.

## Verification Strategy

| Check | How |
| --- | --- |
| Parity accepts both owners and no other | `scripts/shift-left/test-shift-left-parity.sh` |
| The doctor and the shim accept both hook URLs | `test-doctor.sh`, `test-shift-left-shim.sh` |
| The bump moves old calls to the org | `tests/unit/test_suite_bump.py` |
| No call here names the old owner | `tests/unit/test_self_pins.py` |
| The signer default matches the org only | `tests/unit/test_reusable_image.py` |
| Another repo passes parity after the change | Run the check on a uFawkesDojo clone with its calls renamed |
| Preflight takes both image addresses and no other | `tests/unit/test_ci_image_owner.py` |
| Release match follows the devcontainer's address | `images/ci/tests/test-release-match.sh` |
| CI starts again | The checks on this change's own PR run |
| A real signature verifies | Not proven here: the next signed image shows it |
