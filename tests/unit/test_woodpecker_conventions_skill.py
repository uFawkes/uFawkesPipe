from pathlib import Path

SKILL = (
    Path(__file__).parent.parent.parent
    / ".agents"
    / "skills"
    / "woodpecker-pipeline-conventions"
    / "SKILL.md"
)


def test_skill_has_frontmatter_and_core_rules():
    text = SKILL.read_text(encoding="utf-8")
    assert text.startswith("---\nname: woodpecker-pipeline-conventions\n")
    for rule in ("latest", "from_secret", "/bin/sh", "Ask the owner first"):
        assert rule in text


def test_claude_skills_dir_is_a_link_not_a_copy():
    root = SKILL.parents[3]
    assert (root / ".claude" / "skills").resolve() == root / ".agents" / "skills"
