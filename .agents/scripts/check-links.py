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


def is_declared_submodule_target(path: Path) -> bool:
    """Accept links into submodules whose contents are not checked out in CI."""
    gitmodules = ROOT / ".gitmodules"
    if not gitmodules.exists():
        return False

    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return False

    for line in gitmodules.read_text().splitlines():
        match = re.match(r"\s*path\s*=\s*(.*?)\s*$", line)
        if not match:
            continue
        submodule = Path(match.group(1))
        if relative == submodule or submodule in relative.parents:
            return True
    return False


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
            targets = candidates(path, target)
            if not any(candidate.exists() for candidate in targets) and not any(
                is_declared_submodule_target(candidate) for candidate in targets
            ):
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: broken Obsidian link: {target}")

        for match in MARKDOWN_LINK.finditer(line):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if not target or re.match(r"^(?:https?|mailto|ftp):", target):
                continue
            target = target.split("#", 1)[0]
            if target:
                destination = path.parent / target
                if not destination.exists() and not is_declared_submodule_target(destination):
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
