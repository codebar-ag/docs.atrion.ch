---
description: "The atrion MCP server: connect AI assistants such as Claude to atrion, authentication through OAuth 2.0, tools and security."
---

# MCP server

Through the Model Context Protocol (MCP), an AI assistant such as Claude works directly with atrion: searching mandates, creating contacts, assigning party members. It sees and may do exactly what the signed-in person may.

<div class="atrion-karten" markdown>
[**MCP tools** All tools with area, type and right.](werkzeuge/index.md)
[**Connecting to Claude** Add atrion as a connector in Claude.](einrichten/claude-verbinden.md)
</div>

## Address

The MCP server runs at `/atrion/mcp` on the address of your instance, for example `https://kunde.atrion.ch/atrion/mcp`. It speaks Streamable HTTP without sessions: every message is a JSON-RPC `POST`. It speaks exactly one revision of the protocol, `2026-07-28`: every request names it in `params._meta` and in the header `MCP-Protocol-Version`. An older client that starts with `initialize` gets `400` and the name of this revision.

## Authentication

atrion only accepts tokens from its own OAuth 2.0 server, with the scope `mcp`.

- **With a person signing in:** An assistant such as Claude signs in by itself. It finds the server through `/.well-known/oauth-protected-resource/atrion/mcp`, registers itself if needed and sends the person to sign in to atrion. There they confirm how long access should last. Granted access is listed under [Connected apps](einrichten/verbundene-apps.md) and can be revoked there.
- **Own programs without a person:** An administrator generates a client secret on the API client. The program uses it to get a token with scope `mcp` through client credentials and sends it as `Authorization: Bearer <token>`, see [Connecting your own program through MCP](einrichten/mcp-schluessel.md).

Without a token or with a wrong one, the server responds with `401` and a `WWW-Authenticate` hint pointing to the sign-in.

## Tools

Every [operation of the API](../api/referenz/index.md) is a tool with the same name and the same input fields, for example `mandate_search` or `membership_create`. A few exist over REST only: the batch call (`batch`), everything that changes AI providers, their models and uses, and the fixed lists of the master data. `tools/list` only shows what the person may do; a "read only" client only sees reading tools. Writing tools know `dry_run` to only check first. Where a reason (`reason`) or a note (`note`) is required, the tool asks for it like the web interface, see [Writing](../api/grundlagen.md#writing). Searches return 50 entries per page with a cursor for the next one.

## Knowledge of atrion

The MCP server carries this documentation, so that an assistant understands atrion before it acts: what mandates, parties and contacts are, which rules apply (for example, every party always has at least one member) and who may do what.

- When it connects, the assistant receives an overview of the concepts, rules, roles and way of working.
- With the tools `docs_search` and `docs_read` it searches and reads every page of this documentation, in the language of the signed-in person (German, English, French or Italian).
- Every tool names the page that explains it.
- The pages are also available as MCP resources `atrion://docs/<language>/<path>`.

The documentation is part of atrion itself; the server needs no internet access for it.

## Security

- Requests from the browser must come from an allowed address (header `Origin`). Operations enters further addresses, separated by commas, in the system parameter `atrion_api.mcp_allowed_origins`.
- Every tool call is in the audit log, with person, client, tool and result, see [Tracing MCP calls](einrichten/mcp-protokolle.md).
- Rate limits apply as for the REST API.
