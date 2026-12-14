# Cerebrum Metadata Schema

I use minimal YAML frontmatter on top-level project and area records so Minerva can identify what needs attention without inferring meaning from prose.

## Shared Fields

Every top-level record declares:

```yaml
type: project
status: active
priority: medium
```

- `type` identifies the record as `project`, `area`, `protocol`, `cycle`, or `redirect`.
- `status` is one of `active`, `paused`, `completed`, or `archived`.
- `priority` is one of `critical`, `high`, `medium`, or `low`.

I use `project` and `area` records in the Minerva attention view. I keep protocols, cycles, and redirects available for navigation without treating them as ordinary projects.

## Project Fields

Each project may also declare:

```yaml
next_action: null
due_date: null
review_date: null
```

An active project needs a `next_action` and a `due_date` before it can be fully represented in an attention lane. I use `null` while backfilling when I have not decided a value. [[../Reviews/Needs Metadata.base|Needs Metadata]] shows the incomplete record so I can resolve it without guessing.

I use `review_date` when I pause a project and want it to return to attention.

## Area Fields

Each area may also declare:

```yaml
next_action: null
due_date: null
review_date: null
```

An active area needs a `review_date` so I know when to review its standard, current concern, and next action. I use `next_action` and `due_date` when a specific task or time-sensitive commitment needs to appear in my life to-do list. These fields remain optional for areas without a current task.

## Dates

I use ISO dates in `YYYY-MM-DD` format. I keep dates as YAML values rather than duplicating them in prose.

## Scope

I apply this schema to canonical project and area records in `Projects/` and `Areas/`, including nested development projects such as the records under `Areas/Minerva/`.

I do not apply it to folder guides, collection indexes, templates, or legacy migration containers such as the imported folders under `Projects/Perseus/` and the lifecycle folders in Absent Light. Those folders can adopt their own conventions if I later make them active records.
