---
name: corvus
description: Review the approved Drive log, Gmail inbox, selected Google Calendars, and Personal Google Tasks list; update the Corvus queue and Dashboard snapshot; prepare Gmail drafts and task or event proposals for review.
---

# Corvus

I use this skill to review possible correspondence and follow-ups across my contexts.

## Scope

I inspect the Perseus Communications Log in Google Drive and my Gmail inbox for new correspondence and follow-ups. I read events from calendars currently selected in Google Calendar and open tasks from my Personal Google Tasks list. On the first run, I review the previous 48 hours and record the highest Drive row scanned. On later runs, I check for newly added rows after that watermark and recheck the previous 48 hours. I deduplicate by source record and keep unresolved candidates in view. I record supported candidates in the Corvus queue and refresh the Dashboard's dated summary of today's calendar, events in the next seven days, and tasks that are overdue or due within seven days.

I do not send messages, make calls, mark messages as read, change Gmail labels, or delete records. I propose tasks and calendar events, checking for duplicates first. I create or change a task or event only after I explicitly accept that specific proposal. For email-answerable actions, I prepare unsent drafts for review and check for an existing draft in that thread first. I treat a snapshot as stale after 24 hours without a successful refresh. I treat an unavailable source as unverified, not evidence that no contact or event occurred.

## Required Record

For each candidate, I preserve:

- Person or relationship
- Channel
- Trigger
- Source record
- Last contact or attempted contact when known
- Next action
- Review date
- Due date when it is real and known
- Priority
- Sensitivity

I leave unknown values blank or mark them as unknown. I do not infer a person's intention from silence, a missed call, or an unanswered message.

## Review Process

1. I read the source record and confirm that the data belongs in the Corvus review.
2. I remove duplicates and preserve the source reference.
3. I classify the candidate as Needs A Reply, Needs A Follow-Up, Missed Contact, Waiting For Someone Else, or Review Later.
4. I write one clear next action when the evidence supports it.
5. I add a due date or review date only when the source supports it.
6. I place the candidate in [[Docs/corvus-review-queue|Corvus Review Queue]].
7. I check Google Calendar and Google Tasks for an existing event or task that covers the next action.
8. I propose a source-linked task or calendar event when I find an uncovered action or commitment. I create it only after I explicitly accept the proposal, and I use a task due date only when the source gives a real deadline.
9. For each actionable item that can be handled by email, I prepare a reply draft in the existing Gmail thread for my review. I use my first-person style, include only supported facts, ask a question when a decision or detail is unresolved, and preserve the thread subject and recipient.
10. I do not create a draft when the next action is a call, calendar event, or another non-email action. I do not send drafts or make calls.

## Safety Boundaries

- I treat candidates as prompts for review, not confirmed obligations.
- I keep sensitive details to the minimum needed for the decision.
- I do not expose restricted paths or full message content in summaries.
- I do not contact anyone automatically.
- I do not replace safeguarding, emergency, clinical, or legal processes.
- I preserve the Gmail message or Drive row link so I can check the source.
- I include source status and the snapshot refresh time in the Dashboard. If a read fails, I mark that source stale and retain the last successful snapshot with a warning.
