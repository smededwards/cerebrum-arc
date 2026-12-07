# Lucian MCP Roadmap

I am building Lucian as the protocol layer that connects Cerebrum, my phone, GitHub, Codex, and the services I use around them.

## Current Position

I have a working local Node.js MCP prototype. It runs over stdio and can synchronise the vault, read notes, search the vault, and return my current attention.

My next aim is to make the same capabilities available when my Mac is switched off.

## Areas I Need To Address

### Repository Structure

I need to bring the MCP service into the main Lucian repository while keeping the Android application and remote service as separate applications.

I expect the structure to become:

```text
lucian/
├── apps/android/
├── services/mcp/
├── packages/protocol/
└── docs/
```

### Shared Protocol Contracts

I need to define the shared JSON schemas for tools, errors, records, synchronisation results, and protocol versions.

The Android application, MCP service, and future clients should use the same contracts without needing to share a programming language.

### Local And Remote Transports

I need to keep stdio for local Mac development and add Streamable HTTP for remote access.

Both transports should expose the same read-only tools before I add controlled writes.

### Remote Vault Access

I need to remove the Mac checkout as a hard dependency for remote operation.

The hosted service should read the private Cerebrum repository through a guarded GitHub adapter, maintain a safe index, and preserve the last-known attention summary.

### Scheduled Work

I need to define scheduled jobs for daily synchronisation, index refresh, weekly review preparation, health checks, and failure reporting.

I will keep scheduled work separate from MCP request handling so a failed scheduled job does not make the MCP endpoint unavailable.

### Security And Privacy

I need to protect the HTTP endpoint with authentication, keep GitHub credentials in deployment secrets, exclude sensitive paths by default, disable response caching, and retain only metadata in operational logs.

### Hosting

I need to test a free hosted deployment before paying for additional Cloudways infrastructure.

My first candidates are a Cloudflare Worker or a separate Node.js service. I will not place Lucian directly inside my existing Autonomous WordPress application without confirming that its routing and runtime boundaries are safe.

### Mobile Integration

I need to make the Lucian Android application push captures to GitHub, pull the latest state, show the last successful sync, report conflicts, and request an explicit sync.

### Testing And Operations

I need fixture, integration, safety, transport, synchronisation, authentication, and failure-recovery tests.

I also need a small operational view showing the last sync, repository revision, index revision, warnings, and service health.

## Corvus Implementation Path

I use Corvus as a protocol for maintaining important relationships and follow-ups. Corvus should operate across my contexts rather than becoming another place where I duplicate contact information.

### Phase 1: Define The Record

I need to agree the minimum follow-up record:

- Person or relationship
- Channel
- Trigger
- Last contact or attempted contact
- Next action
- Review or due date
- Status
- Source record
- Sensitivity level

### Phase 2: Read Existing Signals

I need Corvus to identify possible follow-ups from:

- Missed calls
- Messages that need a response
- Manually captured promises to contact someone
- Calendar events and deadlines
- Existing tasks

Corvus should present these as review candidates rather than assuming that every missed call or unanswered message requires action.

### Phase 3: Create A Review Queue

I need Corvus to produce a focused queue with separate categories for:

- Needs a reply
- Needs a follow-up
- Missed contact
- Waiting for someone else
- Review later

The first version should be read-only and should create previewable task proposals rather than sending messages or creating tasks automatically.

### Phase 4: Connect To The Task System

I need to choose where accepted Corvus follow-ups become tasks, how reminders are timed, and how completed contact is recorded.

I will keep the original contact history in its appropriate context and use the task system only for the next action.

### Phase 5: Add Controlled Actions

Only after the read-only flow is reliable, I may allow Corvus to create or reschedule a task after explicit approval. Corvus should never send a message or make a call automatically.

## Immediate Next Actions

1. I will confirm the existing Lucian application repository and import the MCP service into it.
2. I will define the shared protocol schemas.
3. I will add Streamable HTTP while preserving local stdio.
4. I will implement the remote GitHub vault adapter.
5. I will build Corvus read-only detection from the existing call, message, and task data.
6. I will test the phone-to-GitHub-to-Lucian-to-Codex path with the Mac switched off.
