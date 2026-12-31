# Plan: move to the uFawkes images of uFawkesAI v3.3.0

**Traces to:** the image move chosen in uFawkes/uFawkesAI#386.

## Changes

| Step | What |
| --- | --- |
| S1 | The CI image and the devcontainer come from `ghcr.io/ufawkes`, both on uFawkesAI 3.3.0. They move together, because Pre-flight fails when they come from different releases |
| S2 | ShellCheck 0.12 in the new image reports SC2337: with `pipefail`, `cmd \| grep -q` can fail although it matched, because `grep` stops early and `cmd` dies writing to a closed pipe. Those lines now give `grep` its input with `<<<` or `< <(cmd)` |

What each check looks for doesn't change.

## Verification Strategy

| Check | How |
| --- | --- |
| Both pins come from one release | Pre-flight's release match on the pull request |
| No SC2337 left | ShellCheck 0.12 and actionlint over every script and workflow; Pre-flight runs both in the new image |
| The checks still accept and refuse the same things | `scripts/test-check-secret-detection.sh`, and `scripts/commit-msg.sh` with a good and a bad message |
| Not covered | Opening the devcontainer on the new image |
