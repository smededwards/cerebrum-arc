#!/usr/bin/env python3
"""Check local Markdown links and Obsidian links while preserving templates."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
MARKDOWN_LINK = re.compile(r"(?<!!)(?:\[[^\]]*\])\(([^)]+)\)")


def nested_repository(path: Path) -> bool:
    parent = path.parent
    while parent != ROOT:
        if (parent / ".git").exists():
            return True
        parent = parent.parent
    return False


def candidates(path: Path, target: str) -> list[Path]:
    target_path = Path(target)
    bases = []
    base = path.parent
    while True:
        bases.append(base)
        if base == ROOT:
            break
        base = base.parent

    result = []
    for base in bases:
        candidate = base / target_path
        result.append(candidate)
        if not target_path.suffix:
            result.extend((candidate.with_suffix(".md"), candidate / "README.md"))
    return result


def is_template_placeholder(target: str) -> bool:
    return (
        target.endswith("/")
        or "{{" in target
        or "}}" in target
        or target == "Companies/Company name"
    )


def check_file(path: Path) -> list[str]:
    errors = []
    in_fence = False
    for line_number, line in enumerate(path.read_text().splitlines(), start=1):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        for match in WIKILINK.finditer(line):
            target = match.group(1).strip().rstrip("\\")
            if is_template_placeholder(target):
                continue
            if not any(candidate.exists() for candidate in candidates(path, target)):
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: broken Obsidian link: {target}")

        for match in MARKDOWN_LINK.finditer(line):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if not target or re.match(r"^(?:https?|mailto|ftp):", target):
                continue
            target = target.split("#", 1)[0]
            if target and not (path.parent / target).exists():
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: broken Markdown link: {target}")
    return errors


def main() -> int:
    paths = [ROOT / value for value in sys.argv[1:]] if len(sys.argv) > 1 else list(ROOT.rglob("*.md"))
    files = [
        path for path in paths
        if path.is_file() and ".git" not in path.parts and ".codex" not in path.parts and not nested_repository(path)
    ]
    errors = [error for path in sorted(files) for error in check_file(path)]
    if errors:
        print("Broken local links found:")
        print("\n".join(errors))
        return 1
    print("All local Markdown and Obsidian links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
