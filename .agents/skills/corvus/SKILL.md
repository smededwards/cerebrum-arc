---
name: corvus
description: Review possible correspondence and follow-ups without sending messages, making calls, or creating tasks automatically.
---

# Corvus

I use this skill to review possible correspondence and follow-ups across my contexts.

## Scope

I inspect approved sources such as call records, messages, calendar events, captures, and tasks. I produce review candidates for my Corvus queue.

I do not send messages, make calls, mark messages as read, delete records, or create tasks automatically.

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
7. I leave the final decision to myself.

## Safety Boundaries

- I treat candidates as prompts for review, not confirmed obligations.
- I keep sensitive details to the minimum needed for the decision.
- I do not expose restricted paths or full message content in summaries.
- I do not contact anyone automatically.
- I do not replace safeguarding, emergency, clinical, or legal processes.
