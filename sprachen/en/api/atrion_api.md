---
modul: atrion_api
version: 20.0.2.0.0
quelle: 04a4eee
description: "The atrion API app: connect programs over REST and AI assistants such as Claude or ChatGPT over MCP to atrion securely."
---

# atrion API

Connects other programs over REST and AI assistants such as Claude, ChatGPT or Copilot Studio over MCP to atrion.

## Purpose

Every function of atrion is also available as an interface: for an accounting system, an import from a legacy system or an AI assistant that searches mandates or creates contacts on your behalf. You decide who has access, what they see and how much they may ask, and you see every request in the audit log.

| Way | For whom |
|---|---|
| **API client** with client ID and client secret | Programs that work on their own, for example a nightly export or an import. The program uses them to get a token itself (OAuth 2.0, client credentials). |
| **Connected app** | Apps such as Claude or ChatGPT that a person connects with their own login and that work with that person's own rights (OAuth 2.0 with sign-in) |

Both ways run over OAuth 2.0. atrion does not accept fixed keys that never expire for REST and MCP.

## Installation

Search for *atrion API* under **Apps** and install it. It depends on [atrion](../benutzer/verwaltung/atrion.md). It is step 4 of the setup. Afterwards the areas **API** and **MCP** are under **Administration › Interfaces**. Both are built the same way: **Overview** with the **Calls** and **Connections** buttons, the clients, **Connected apps**, what is available (**API endpoints** or **MCP tools**), **Settings** and **Rate limits**. The calls and connections are in the audit log; the buttons open it already filtered.

## Features

| Feature | Where |
|---|---|
| [Creating an API client](einrichten/api-client-anlegen.md) | **Administration › Interfaces › API › API clients** |
| Viewing API endpoints | **Administration › Interfaces › API › API endpoints** |
| [Rate limits](einrichten/rate-limits.md) | **Administration › Interfaces › API › Rate limits** and **Administration › Interfaces › MCP › Rate limits** |
| [Tracing API calls](einrichten/api-protokolle.md) | **Calls** and **Connections** buttons on **Administration › Interfaces › API › Overview**, **Calls** in the API client |
| [API settings](einrichten/api-einstellungen.md) | **Administration › Interfaces › API › Settings** |
| [Connecting Claude to atrion](../mcp/einrichten/claude-verbinden.md) | in Claude: **Settings › Connectors** |
| [MCP settings](../mcp/einrichten/mcp-einstellungen.md) | **Administration › Interfaces › MCP › Settings** |
| [Creating an OAuth client](../mcp/einrichten/oauth-client-anlegen.md) | **Administration › Interfaces › MCP › OAuth clients** |
| [Connecting your own program through MCP](../mcp/einrichten/mcp-schluessel.md) | **Administration › Interfaces › API › API clients** |
| [Connected apps](../mcp/einrichten/verbundene-apps.md) | **Administration › Interfaces › MCP › Connected apps** and **Administration › Interfaces › API › Connected apps** |
| [MCP tools](../mcp/einrichten/mcp-werkzeuge.md) | **Administration › Interfaces › MCP › MCP tools** |
| [Tracing MCP calls](../mcp/einrichten/mcp-protokolle.md) | **Calls** and **Connections** buttons on **Administration › Interfaces › MCP › Overview** |

Technical details are in the [API documentation](grundlagen.md) and the [MCP documentation](../mcp/mcp-server.md).

**Import from a legacy system.** The atrion importer takes over data from a legacy system through an ordinary API client. It may do what the client's user may do: with the **atrion Administrator** role it creates managements and teams, records for every record where it comes from, and takes over mandates in their previous state (create mandates that have already ended, activate, terminate and archive them). A dry run of the importer is a single event in the audit, not thousands of changes. What the importer created stays like any other record: undoing a whole run at once or deleting all data is not possible through the interface.

## Settings

Under **Administration › Interfaces › API › Settings** (REST API):

| Setting | Meaning |
|---|---|
| OpenAPI | The description of the REST interface |
| Client credentials token | How long a program's token is valid |
| Rate limits | Leads to the list of limits, also under **Administration › Interfaces › API › Rate limits** |

Under **Administration › Interfaces › MCP › Settings**:

| Setting | Meaning |
|---|---|
| MCP address | The address you enter in Claude, ChatGPT or Copilot Studio as a connector |
| Consent, Longest consent | How long a connected app may work without new consent |
| Access token | How long a token is valid; the app renews it itself |

## Access rights

Only **atrion Administrator** sees the areas **API** and **MCP**. An API client only sees the mandates you release to it, and with **Read only** it cannot change anything. A connected app works with the rights of the person who connected it. atrion shows a client secret only once and stores it only encrypted. A new secret replaces the old one immediately. Deactivating a client deletes all its tokens.

**atrion Administrator** sees the calls through REST and MCP and the connections in the audit log, even without the rights of the [audit](../benutzer/administration/audit/audit_trail.md); only people with **Audit: Read** see the rest of the audit.
