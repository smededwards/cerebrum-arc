# Corvus Protocol

I use Corvus as a protocol for maintaining important relationships and follow-ups.

## Purpose

I use Corvus to remind myself to contact people, follow up on missed calls, and respond to messages that need attention.

## Triggers

- I identify a missed call that needs a response.
- I receive a message that needs a later reply.
- I agree to contact someone or follow up by a particular date.
- I notice that an important relationship has gone quiet and needs deliberate attention.

## Workflow

1. I review the [Perseus Communications Log](https://docs.google.com/spreadsheets/d/1jmRoRM0xhKMh4_t-4OSscwqlLiUn8uhXa0zJNoag1mQ/edit) and my Gmail inbox each day.
2. I check the source dates and available sync information before treating a missing record as meaningful. Lucian targets a 6:00am local sync, which Android may defer. I report an unverified or stale source and do not treat it as evidence that no contact occurred.
3. I capture each supported candidate in the [[corvus-review-queue|Corvus Review Queue]], preserving its source link and the person, channel, trigger, last contact when known, next action, review date, due date when real, priority, and sensitivity.
4. I remove duplicates by source record and refresh the Dashboard with a dated summary of today's calendar, events in the next seven days, tasks due or overdue, and source freshness. I keep source links in Google Calendar, Google Tasks, or the Corvus queue.
5. For each actionable item I could handle by email, I check for an existing draft and prepare a reply in the existing Gmail thread for my review. I use my first-person style, include only supported facts, and ask a question when a decision or detail is unresolved. I never send a draft.
6. I check Google Calendar and Google Tasks before proposing an event or task. I create a task or calendar event only after I explicitly accept that proposal. I keep a source link in task notes and use a due date only when the source gives a real deadline.
7. I decide whether to contact anyone. A task records my next action; a draft waits for my review.
8. I close or reschedule a follow-up when I have a clear outcome.

### Daily Review

I schedule the daily review for 6:00am Europe/London. On the first run, I review the previous 48 hours and record the highest Drive row scanned. On later runs, I check for rows added after that watermark and recheck the previous 48 hours so a delayed Lucian sync is still visible. I deduplicate by source record and keep unresolved queue items visible. I read events from calendars currently selected in Google Calendar and open tasks from my Personal Google Tasks list. I include today's events, the next seven days, and tasks that are overdue or due within seven days in the Dashboard snapshot. I treat the snapshot as stale after 24 hours without a successful refresh. I do not mark messages as read, send messages, make calls, change Gmail labels, or delete records. I prepare email drafts for my review. I create or change tasks and calendar events only after I explicitly accept the specific proposal. I record the review date and whether each source was available in the Corvus Review Queue. If a source cannot be checked, I mark that part of the Dashboard snapshot stale, retain the last successful data with a warning, and leave its candidates unchanged.

I use Lucian's daily 6:00am target sync to bring call and text records into their Google Sheets for review. Android may defer the run, so I check Lucian's last attempt and last successful sync when I need to confirm that current records arrived. I do not treat an absent or failed sync as evidence that no contact occurred.

## Boundaries

- I do not treat Corvus as a replacement for urgent safeguarding, emergency, or clinical processes.
- I keep sensitive personal details to the minimum needed for the follow-up.
- I record a missed contact as a prompt to review, not as proof that someone intentionally ignored me.

## Current Status

I can read the Perseus Communications Log, Gmail, Google Calendar, and my Personal Google Tasks list during the daily review. The Corvus Review Queue is my communication inbox, and the Dashboard links to it and shows a dated calendar and task snapshot. Corvus prepares Gmail drafts for my review when an action can be handled by email. It does not contact anyone or create tasks and events without my explicit acceptance.

## Development Note

I use Corvus to review sources and prepare follow-up proposals. It checks my calendar and task list, refreshes the Dashboard snapshot, and prepares unsent email drafts for my review. I accept a specific proposal before Corvus creates a task or calendar event.

I have recorded the wider Lucian and Corvus implementation path in [[lucian-mcp-roadmap|Lucian MCP Roadmap]]. I use [[corvus-review-queue|Corvus Review Queue]] as the first review surface and [[corvus-follow-up-schema.yml|Corvus Follow-up Schema]] as the minimum record contract.
