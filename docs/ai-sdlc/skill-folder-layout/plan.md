# Plan: Pipe skills load in Claude Code

The five skills were flat `.md` files in `.agents/skills/`, which Claude Code does
not load. Each now lives in `.agents/skills/<name>/SKILL.md` with `name` and a
"Use when" `description`. `scripts/validate-agents.sh` and the two skill tests
follow the new paths. `AGENTS.md` repo references point at the `uFawkes` org.
Skill bodies are unchanged.

## Verification Strategy

| Criterion | Evidence |
|---|---|
| All five skills load | Clean Claude Code 2.1.358 run listed none before and all five after |
| Validator still covers the skills | `scripts/validate-agents.sh` passes and reports 5 skills |
| Other harnesses keep their links | `scripts/check-harness-parity.sh` passes |
| No new test failures | `tests/unit` failures identical before and after in the same environment |
