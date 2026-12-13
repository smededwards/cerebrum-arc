# Cerebrum Repository Guidance

## Purpose

I use Cerebrum as my personal Second Brain and Bullet Journal system, with Obsidian, Notion, Codex, and related tools.

## Structure

- I use `Cerebrum.md` as my central catalogue of projects, life areas, cycles, and archives.
- I use `Inbox/Daily Capture/` as the temporary landing place for unprocessed capture.
- I use `Projects/` for one expandable folder and README for each named project.
- I use `Areas/` for ongoing life responsibilities.
- I use `Protocols/` for repeatable operating rules and methods that guide my Projects and Areas.
- I use `Reviews/` for my weekly, 15 day, and 90 day review rhythms.
- I use `Docs/` for system documentation and durable guides.
- I use `Aether/` as the archive for completed, inactive, or reference material.
- I use `.agents/skills/` for reusable skills and guidance for the Cerebrum system.
- I use `.agents/scripts/` for repository maintenance and audit scripts.
- I use `Plan Second Brain and Bullet Journal System.md` to record the agreed operating model and future development path.

## Working Rules

- I preserve my existing names and folder structure unless I request a rename.
- I keep project records distinct from ongoing life areas.
- I start with lightweight structure and add fields or automation only when a real need appears.
- I do not move material to Aether without confirming that it is complete, inactive, or reference-only.
- I keep README files useful as entry points by explaining the role, current status, next action, and important links.
- I keep skills within the boundaries in `.agents/skills/TOOL-BOUNDARIES.md` and their declared scope.
- When I run writing skills across Cerebrum, I review vault content but exclude the `.agents/skills/` folder itself.
- Whenever I create or edit written content, I run the `First Person` skill in `.agents/skills/first-person/SKILL.md`. It runs `write-like-me:write-like-me`, `humanizer`, and `grammar-check` in that order.

## Reply Style

- I use the `i-have-adhd` response style when replying about Cerebrum work: lead with the answer or next action, number multi-step instructions, and keep the visible working set concise.
- I make progress clear while work is underway and give one concrete next action when something remains open. I avoid forced recaps, estimates, or next steps when they add no value.
- I keep relevant details when completeness matters. I follow the current request and higher-priority instructions if a style rule conflicts with them.
- I use the skill only when explicitly invoked in other contexts; this guidance sets the default for Cerebrum work.

## Pull Requests

- I name branches using the Conventional Commit type directly, such as `feat/cerebrum-vault-expansion`, `fix/links`, or `docs/agents`.
- I do not add a `codex/` prefix to branch names.
- I use Conventional Commits for every pull request title.
- I use a supported type such as `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, or `ci`.
- I use the form `type(scope): description`, with the scope optional.
- My examples are `docs(agents): define repository workflow` and `feat(inbox): add daily capture index`.
- I use GitHub Actions to check pull request titles, commit messages, and Markdown formatting.
- I write all visible Markdown headings in Title Case and rely on the Markdown heading case check to block inconsistent headings.
- I use plain ASCII punctuation in vault text and avoid typographic quotes, smart apostrophes, decorative arrows, box-drawing characters, and emoji.
- I use `.agents/scripts/check-cerebrum.py` to audit the Cerebrum structure.
- I use `.agents/scripts/check-markdown-headings.py` to audit Markdown heading case.
- I use `.agents/scripts/check-plain-text.py` to audit text for forbidden typographic and decorative characters.
- I use `.agents/scripts/check-links.py` to verify local Markdown and Obsidian links.
- I require the `Conventional Commit title`, `Conventional Commit messages`, `Markdownlint`, `Markdown heading case`, `Plain text characters`, and `Cerebrum structure` checks before I merge a pull request when GitHub branch protection allows it.
