#!/usr/bin/env python3
"""Reject typographic and decorative characters that do not belong in vault text."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]

# Keep ordinary language characters such as £ and accented names. These are
# punctuation and decoration that can be introduced accidentally by editors.
FORBIDDEN = {
    chr(code)
    for code in (
        0x2013,
        0x2014,
        0x2018,
        0x2019,
        0x201C,
        0x201D,
        0x00B7,
        0x2500,
        0x251C,
        0x2514,
        0x2192,
        0x2195,
        0x00A7,
        0x00B2,
        0x1F680,
        0x1F4A1,
    )
}


def belongs_to_nested_repository(path: Path) -> bool:
    parent = path.parent
    while parent != ROOT:
        if (parent / ".git").exists():
            return True
        parent = parent.parent
    return False


def text_files(paths: list[str] | None = None) -> list[Path]:
    candidates = [ROOT / path for path in paths] if paths else list(ROOT.rglob("*"))
    return sorted(
        path
        for path in candidates
        if path.is_file()
        and ".git" not in path.parts
        and ".codex" not in path.parts
        and not path.is_relative_to(ROOT / ".agents/skills/planning-with-files")
        and not belongs_to_nested_repository(path)
    )


def check_file(path: Path) -> list[str]:
    try:
        content = path.read_text()
    except UnicodeDecodeError:
        return []

    errors = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        found = sorted({character for character in line if character in FORBIDDEN})
        if found:
            codepoints = ", ".join(f"U+{ord(character):04X}" for character in found)
            errors.append(f"{path.relative_to(ROOT)}:{line_number}: forbidden characters: {codepoints}")
    return errors


def main() -> int:
    errors = [error for path in text_files(sys.argv[1:] or None) for error in check_file(path)]
    if errors:
        print("Vault text contains forbidden typographic or decorative characters.")
        print("Use plain ASCII punctuation and replace the characters below:")
        print("\n".join(errors))
        return 1

    print("Vault text uses the approved plain-text character set.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
