---
type: protocol
status: active
priority: medium
---

# Minerva Attention System

## Purpose

I use Minerva as my trusted attention layer. It helps me see what needs attention across my finite projects and ongoing life areas without making me maintain a separate task database.

I keep the view deliberately split. Projects and areas appear together when I decide what needs attention, while each type keeps its own record rules.

I use the minimal YAML frontmatter defined in [Cerebrum Metadata Schema](../Docs/metadata-schema.md). I use explicit fields only; I do not infer attention from note prose.

## Google Drive

I keep the corresponding [Minerva Protocol folder](https://drive.google.com/drive/folders/1okz0AOADILlijFUI6WlmtVKTP4BUzNMz) in Google Drive.

## What I Put In The View

I include an item when it is active, paused but due for review, time-sensitive, or waiting for a decision or response.

I leave completed and reference-only material out of the active view. I move it to Aether only when I have confirmed that it is complete, inactive, or reference-only.

## Project Attention Rules

I treat a project as a finite effort with an intended outcome or finish point. Each project that needs attention should show:

- Desired Outcome
- Current Status
- Next Action
- Due Date, when relevant
- Review Date, when paused

I use the Next Action to decide what I can do next. I use the Due Date to identify time-sensitive work. I use the Review Date to bring paused work back for a decision.

## Area Attention Rules

I treat an area as an ongoing responsibility that has a standard to maintain. Each area that needs attention should show:

- Standard To Maintain
- Current Concern
- Next Action, when needed
- Due Date, when a concern or commitment is time-sensitive
- Review Date, when paused

I do not force an area to have a finish date. I use its current concern and next action to decide whether it needs attention this week.

## Attention States

### Due Soon

I see a project or area here when its due date is overdue or falls within the next seven days.

### Next Action

I see an active record here when it has a next action and is not already due within the next seven days.

### Paused / Review

I see a paused record here when its review date is due.

### Waiting

I do not have an explicit waiting field in the current schema, so the Dashboard does not infer this state from note text. I will add a structured waiting field if I need a reliable waiting lane.

### Needs Metadata

I review missing required fields in [[../Reviews/Needs Metadata.base|Needs Metadata]]. I keep this system-maintenance view separate from the daily life To-Do cards.

## Weekly Use

During my weekly review, I:

1. clear or classify new captures;
2. check items in Now and Next;
3. review due dates and overdue commitments;
4. update project outcomes, statuses, and next actions;
5. update area concerns and next actions where needed;
6. move waiting items forward when a response or date has arrived;
7. bring paused items back when their Review Date is due; and
8. choose a small set of items for the coming week.

I do not fill empty fields for completeness. I add a field when it helps me make a decision or take the next action.

When an active record lacks the metadata needed for its type, I place it in `Needs Metadata` until I complete the record.

## Dashboard Structure

I use the Dashboard for calendar commitments, Google Tasks and the Life To-Dos table and cards. The cards currently group items into Due Soon, Paused / Review and Next Action. Each card links to the canonical project or area record and its dashboard. The separate Needs Metadata base holds system-maintenance work.

## Maintenance Rule

I start with links and concise status lines. I add tables, queries, or automation only when the weekly review shows that the simple view is no longer reliable.
