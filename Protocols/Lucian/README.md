---
type: protocol
status: active
priority: medium
---

# Lucian

## Role

I use Lucian as the protocol for carrying information between my personal and professional hemispheres. The name comes from my writing about the man who ran to Marathon, and the related application implements parts of this protocol.

## Name

Lucian comes from the Latin root associated with light. I also connect the name to my writing about the man who ran to Marathon, so it carries both the idea of illumination and the idea of carrying information between places.

## Google Drive

I keep the corresponding [Lucian folder](https://drive.google.com/drive/folders/1xWvAO0pvm0SqI836k5fRkeYSFaJnWo6d) in Google Drive.

## Code

I keep Lucian's Kotlin Android application in `/Users/smededwards/Developer/Lucian` so that the application code stays with my other development work while this folder records the project's role and decisions.

## Daily Capture And Sync

I use Lucian to send my call log, text messages, and the available seven-day Health Connect summary to their Google Sheets once each day. I schedule the background sync for 6:00am local time and require a network connection. Android may defer WorkManager runs because of battery, connectivity, or device scheduling, so I treat 6:00am as the target time rather than an exact guarantee.

I keep the phone available, grant Lucian its phone, message, contact, and Health Connect permissions, and check the app's `Last attempt` and `Last successful sync` status when I need to confirm a run. Lucian records each failure in its private app storage at `files/sync-errors.log`. The log contains timestamps, the run type, and a safe error category; it does not store message, call, health, or server response contents. I use the latest error shown in the app to diagnose a failed run.

I review the sync status after changing permissions or the app, and I confirm the corresponding Sheets received the new rows. A failed attempt does not count as a successful update. The app keeps the last successful sync time and the number of rows added for calls, messages, and health.

## How I Develop This Protocol

- Desired Outcome:
- Current Status:
- Next Action:
- Due Date:
- Useful Notes And Links:
