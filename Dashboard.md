# Dashboard

## Daily Control

[Open Calendar](https://calendar.google.com/calendar/u/0/r/day) | [Open Google Tasks](https://tasks.google.com/tasks/) | [[Docs/corvus-review-queue|Review Corvus Queue]]

Daily Communication Review (2026-12-14): I checked the Drive call log and Gmail Inbox. WhatsApp and Messenger coverage was partial, and the Lucian sync is unverified. I have existing candidates to review and 0 new email drafts.

### Calendar: Today And Next Seven Days

Calendar refreshed 2026-12-14 01:46 Europe/London. I include calendars currently selected in Google Calendar. The Google Tasks snapshot was last recorded at 00:40 and is under 24 hours old.

- **Today, 13:00:** [Universal Credit review](https://www.google.com/calendar/event?eid=MDM2bmo5aDdxYWM3ZnVxc21oNWtvNm4zcm0gc21lZGVkd2FyZHNAbQ&ctz=Europe/London) and [PLF](https://www.google.com/calendar/event?eid=M2UwYW1uODVwZzJrdmV0ZWZwMzQwZGg2aGkgc21lZGVkd2FyZHNAbQ&ctz=Europe/London) overlap. I need to check the conflict.
- **16 December, 20:00:** [Liverpool vs Bournemouth](https://www.google.com/calendar/event?eid=OGs4cHFnYmE4NDZ0dmQ2aHZmMmNwY3JhazQgMXZmcTRuZWR0cGkxM3J1M3RrMjVicmI1dmdAZw&ctz=Europe/London).
- **17 December, 09:00:** [Law Clinic drop-in](https://www.google.com/calendar/event?eid=NzZsZHBndGEwc3FzcmdiNDQ5bjJpMXFqNnZfMjAyNjEyMTdUMDkwMDAwWiBzbWVkZWR3YXJkc0Bt&ctz=Europe/London).
- **19 December, 17:30:** [Liverpool vs Tottenham Hotspur](https://www.google.com/calendar/event?eid=XzZwZ2o2ZDlnNnRpbTZkOWtjNWdqZ2UxazcxZ200YzFrY2dwNjJvOCAxdmZxNG5lZHRwaTEzcnUzdGsyNWJyYjV2Z0Bn&ctz=Europe/London).
- **21 December, 13:15:** [Universal Credit review](https://www.google.com/calendar/event?eid=MzVmOTZlOWUxamxwYzlsdWFidWVlaWFmNWkgc21lZGVkd2FyZHNAbQ&ctz=Europe/London).

### Google Tasks: Personal List

I have 7 tasks due today, 2 due later this week, and 4 without due dates. I open [Google Tasks](https://tasks.google.com/tasks/) to review or update them. Google Tasks remains the source of truth for task status and completion.

Calendar snapshot: read succeeded for selected calendars. Google Tasks snapshot: read succeeded for my Personal list. I refresh this section during the Corvus daily review and treat it as stale after 24 hours without a refresh. If a source cannot be read, I keep its last successful data with a stale warning.

```base
formulas:
  todo_lane: 'if(note.status == "paused" && note.review_date && note.review_date <= today(), "Paused / Review", if(note.due_date && note.due_date <= today() + "7d", "Due Soon", if(note.status == "active" && note.next_action && note.next_action != "", "Next Action", "")))'
  record_link: 'file.asLink(file.folder.replace(/^(Projects|Areas)\//, ""))'
  dashboard_link: 'file.asLink(file.folder + "/Dashboard")'
filters:
  and:
    - file.ext == "md"
    - file.name == "README"
    - or:
        - note.type == "project"
        - note.type == "area"
properties:
  file.name:
    displayName: Record
  note.type:
    displayName: Type
  note.priority:
    displayName: Priority
  note.next_action:
    displayName: Next Action
  note.due_date:
    displayName: Due Date
  note.review_date:
    displayName: Review Date
  formula.todo_lane:
    displayName: To Do
  formula.record_link:
    displayName: Project Or Area
  formula.dashboard_link:
    displayName: Dashboard
views:
  - type: table
    name: Life To-Dos
    filters:
      and:
        - formula.todo_lane != ""
    order:
      - formula.record_link
      - formula.dashboard_link
      - note.next_action
      - formula.todo_lane
      - note.priority
      - note.due_date
      - note.review_date
  - type: cards
    name: Life To-Do Cards
    filters:
      and:
        - formula.todo_lane != ""
    groupBy:
      property: formula.todo_lane
      direction: ASC
    groupOrder:
      - Due Soon
      - Paused / Review
      - Next Action
    order:
      - formula.record_link
      - formula.dashboard_link
      - formula.todo_lane
      - note.next_action
      - note.due_date
      - note.priority
```
