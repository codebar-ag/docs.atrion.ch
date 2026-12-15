---
description: "The atrion MCP server: connect AI assistants such as Claude to atrion, authentication through OAuth or MCP key, tools and security."
---

# MCP server

Through the Model Context Protocol (MCP), an AI assistant such as Claude works directly with atrion: searching mandates, creating contacts, assigning party members. It sees and may do exactly what the signed-in person may.

<div class="atrion-karten" markdown>
[**MCP tools** All tools with area, type and right.](werkzeuge/index.md)
[**Connecting to Claude** Add atrion as a connector in Claude.](einrichten/claude-verbinden.md)
</div>

## Address

The MCP server runs at `/atrion/mcp` on the address of your instance, for example `https://kunde.atrion.ch/atrion/mcp`. It speaks Streamable HTTP without sessions: every message is a JSON-RPC `POST`.

## Authentication

- **OAuth (recommended):** An assistant such as Claude signs in by itself. It finds the server through `/.well-known/oauth-protected-resource/atrion/mcp`, registers itself if needed and sends the person to sign in to atrion. There they confirm how long access should last. Granted access is listed under [Connected apps](einrichten/verbundene-apps.md) and can be revoked there.
- **MCP key:** For your own programs, an administrator generates a key with scope `mcp` on the API client and sends it as `Authorization: Bearer <key>`, see [Generating an MCP key](einrichten/mcp-schluessel.md).

Without a key or with a wrong one, the server responds with `401` and a `WWW-Authenticate` hint pointing to the sign-in.

## Tools

Every [operation of the API](../api/referenz/index.md) is a tool with the same name and the same input fields, for example `mandate_search` or `membership_create`. `tools/list` only shows what the person may do; a "read only" key only shows reading tools. Writing tools know `dry_run` to only check first. Searches return 50 entries per page with a cursor for the next one.

## Knowledge of atrion

The MCP server carries this documentation, so that an assistant understands atrion before it acts: what mandates, parties and contacts are, which rules apply (for example, a community always has at least two members) and who may do what.

- When it connects, the assistant receives an overview of the concepts, rules, roles and way of working.
- With the tools `docs_search` and `docs_read` it searches and reads every page of this documentation, in the language of the signed-in person (German, English, French or Italian).
- Every tool names the page that explains it.
- The pages are also available as MCP resources `atrion://docs/<language>/<path>`.

The documentation is part of atrion itself; the server needs no internet access for it.

## Security

- Requests from the browser must come from an allowed address (header `Origin`). Operations enters further addresses, separated by commas, in the system parameter `atrion_api.mcp_allowed_origins`.
- Every tool call is in the [MCP log](einrichten/mcp-protokolle.md) and in the audit, with person, client, tool and result.
- Rate limits apply as for the REST API.
