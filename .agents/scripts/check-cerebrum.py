#!/usr/bin/env python3
"""Check the required structure of the Cerebrum repository."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
REQUIRED_FILES = ("AGENTS.md", "Cerebrum.md", "README.md")
REQUIRED_DIRECTORIES = (
    Path("Inbox/Daily Capture"),
    Path("Projects"),
    Path("Areas"),
    Path("Reviews"),
    Path("Docs"),
    Path("Aether"),
    Path(".agents/skills"),
    Path(".agents/scripts"),
)


def main() -> int:
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        if not (ROOT / relative_path).is_file():
            errors.append(f"Missing required file: {relative_path}")

    for relative_path in REQUIRED_DIRECTORIES:
        if not (ROOT / relative_path).is_dir():
            errors.append(f"Missing required directory: {relative_path}")

    projects = ROOT / "Projects"
    for project in sorted(path for path in projects.iterdir() if path.is_dir()):
        if not (project / "README.md").is_file():
            errors.append(f"Project is missing README.md: {project.relative_to(ROOT)}")

    skills = ROOT / ".agents" / "skills"
    for skill in sorted(path for path in skills.iterdir() if path.is_dir()):
        if not (skill / "SKILL.md").is_file():
            errors.append(f"Skill is missing SKILL.md: {skill.relative_to(ROOT)}")

    if errors:
        for error in errors:
            print(error)
        return 1

    print("Cerebrum structure is valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
