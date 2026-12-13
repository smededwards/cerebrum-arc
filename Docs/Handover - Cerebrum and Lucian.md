# Handover: Cerebrum And Lucian

## Naming

- **Cerebrum** is my model: reasoning, memory, classification, and decision-making.
- **Lucian** is my protocol: the coordination layer connecting Obsidian, GitHub, Codex, mobile sync, validation, and controlled updates.
- **MCP** is one interface Lucian exposes to Codex.

## Intended Architecture

```text
Obsidian Mobile
      |
Lucian mobile/sync adapter
      |
Private GitHub repository
      |
Cerebrum checkout on Mac
      |
Lucian local server
      | MCP
Codex
      |
Cerebrum model
```

## Technology Direction

I prefer Node.js and TypeScript because I can share types and validation across:

- Lucian's protocol;
- the Codex MCP server;
- Obsidian integrations;
- mobile clients;
- GitHub synchronisation.

The likely foundation is a TypeScript monorepo with separate packages for:

- `protocol`
- `policy`
- `vault`
- `github`
- `mcp-server`
- `mobile-client`
- `cerebrum`

## Initial Scope

Lucian should initially provide:

- Markdown vault search;
- note reading;
- project and area status;
- weekly-review context;
- backlinks and broken-link detection;
- GitHub synchronisation status;
- previewable edits;
- conflict detection.

The first MCP server should be local and read-only. It should not automatically delete, move, archive, commit, or push.

## Safety Rules

Before applying an edit, Lucian should:

1. Confirm that the local checkout is current.
2. Read the target note's content hash.
3. Refuse to overwrite the note if it changed elsewhere.
4. Generate a diff.
5. Run `.agents/scripts/check-cerebrum.py`.
6. Require explicit approval before committing or pushing.

GitHub should provide synchronisation, history, backup, and recovery. Mobile edits must flow back to the Mac before Codex acts on stale content.

## Domain Decision

I do not currently need `mcp.smededwards.com`.

A domain would only become useful if I later expose Lucian as a remote HTTP service for Codex, mobile clients, or a dashboard. It should be an endpoint, not the primary storage location.

## Next Actions

1. Confirm exactly how the current mobile/Lucian GitHub sync works.
2. Define the Lucian protocol messages and conflict model.
3. Scaffold a TypeScript monorepo in `/Users/smededwards/Developer/`.
4. Implement a read-only local vault adapter.
5. Add the Codex MCP adapter.
6. Add GitHub pull and status support.
7. Test mobile edit -> GitHub -> Mac -> Lucian -> Codex.
8. Add controlled write and push workflows only after the read path is reliable.

No repository files have been changed.
