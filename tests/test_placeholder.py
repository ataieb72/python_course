"""Placeholder test to verify pytest setup."""


def test_project_scaffold_exists() -> None:
    """Confirm the onboarded project structure is in place."""
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    assert (root / "docs" / "prd.md").exists()
    assert (root / ".grok" / "project-instructions.md").exists()