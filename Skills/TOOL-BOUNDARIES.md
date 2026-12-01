# Tool Boundaries

I use these boundaries for skills used in Cerebrum.

## Obsidian And The Repository

I use Obsidian and this repository as my first implementation surface. Skills may read and update Cerebrum files within the requested scope. I use `Cerebrum.md` as my catalogue, `Projects/` for finite projects, `Areas/` for ongoing responsibilities, `Reviews/` for review records, `Docs/` for system documentation, and `Aether/` for the archive.

I use the Dashboard as a working attention view, not as a second database. Skills may update its links and concise attention notes when the canonical records change.

I keep project and area detail in the canonical record. I do not duplicate full records in the Dashboard, task queue, or review files.

## Notion

Notion is part of my planned system, but I have deferred it until my Obsidian setup is working properly. I do not create a second task database or duplicate project records in Notion during this stage.

## Paper Bullet Journal

Paper is my daily control layer. I capture and prioritise there. A skill may process text or images I provide, but it cannot assume access to my paper log.

## Google Workspace And Health Data

When I explicitly request it and an authorised connector is available, a skill may inspect Gmail, Drive, Calendar, or Google Tasks within the requested scope. It may use completed Google Tasks as evidence that I recorded a check-off, but not as proof that I took medication or completed a health action.

I keep health data within Perseus and limit it to the information needed for personal reference, habit tracking, or trend analysis. I do not treat trend analysis as medical diagnosis. A skill must not create, alter, or delete Google Workspace data without my explicit instruction.

## Git And GitHub

Skills may inspect repository state and prepare scoped file changes. I require explicit instruction before any commit, push, pull request, or external message. I use Conventional Commits for pull request titles, and `.github/workflows/conventional-commits.yml` checks them.

## Aether

Aether stores my completed, inactive, or reference material. A skill must not move material there silently. It should identify candidates, explain why each qualifies, and wait for my confirmation before moving them.

## Codex

I use Codex to route work to the appropriate skill, process information, and maintain repository files. A skill must stay within its declared scope and must not infer permission for unrelated external actions.

When a skill identifies a possible archive candidate, it reports the candidate and reason. It waits for my confirmation before moving anything to Aether.
