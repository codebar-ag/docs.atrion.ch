---
modul: atrion_api
version: 20.0.2.0.1
quelle: f191fce9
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

The app is part of every atrion installation, you do not install it separately. The **API** and **MCP** apps are on the home page. Both are built the same way: **Overview** with the **Calls** and **Connections** buttons, the clients, **Connected apps**, what is available (**API endpoints** or **MCP tools**) and **Configuration** with **Settings** and **Rate limits**. The calls and connections are in the audit log; the buttons open it already filtered.

## Features

| Feature | Where |
|---|---|
| [Creating an API client](einrichten/api-client-anlegen.md) | **API › API clients** |
| Viewing API endpoints | **API › API endpoints** |
| [Rate limits](einrichten/rate-limits.md) | **API › Configuration › Rate limits** and **MCP › Configuration › Rate limits** |
| [Tracing API calls](einrichten/api-protokolle.md) | **Calls** and **Connections** buttons on **API › Overview**, **Calls** in the API client |
| [API settings](einrichten/api-einstellungen.md) | **API › Configuration › Settings** |
| [Connecting Claude to atrion](../mcp/einrichten/claude-verbinden.md) | in Claude: **Settings › Connectors** |
| [MCP settings](../mcp/einrichten/mcp-einstellungen.md) | **MCP › Configuration › Settings** |
| [Creating an OAuth client](../mcp/einrichten/oauth-client-anlegen.md) | **MCP › OAuth clients** |
| [Connecting your own program through MCP](../mcp/einrichten/mcp-schluessel.md) | **API › API clients** |
| [Connected apps](../mcp/einrichten/verbundene-apps.md) | **MCP › Connected apps** and **API › Connected apps** |
| [MCP tools](../mcp/einrichten/mcp-werkzeuge.md) | **MCP › MCP tools** |
| [Tracing MCP calls](../mcp/einrichten/mcp-protokolle.md) | **Calls** and **Connections** buttons on **MCP › Overview** |

Technical details are in the [API documentation](grundlagen.md) and the [MCP documentation](../mcp/mcp-server.md).

**Import from a legacy system.** The atrion importer takes over data from a legacy system through an ordinary API client. It may do what the client's user may do: with the **atrion Administrator** role it creates managements and teams, records for every record where it comes from, and takes over mandates in their previous state (create mandates that have already ended, activate, terminate and archive them). Former owners of condominium units come along as history when their first and last day are known. A dry run of the importer is a single event in the audit, not thousands of changes. The importer only creates and changes no existing record. There is one import per instance: atrion refuses a second one. A run that stops is not continued; the instance is set up anew and the import starts again. A run cannot be undone through the interface. The importer never confirms bank accounts: a person does that afterwards, see [Confirming the bank accounts of the mandates](../benutzer/datenqualitaet/index.md#confirming-the-bank-accounts-of-the-mandates).

## Settings

Under **API › Configuration › Settings** (REST API):

| Setting | Meaning |
|---|---|
| OpenAPI | The description of the REST interface |
| Client credentials token | How long a program's token is valid |
| Rate limits | Leads to the list of limits, also under **API › Configuration › Rate limits** |

Under **MCP › Configuration › Settings**:

| Setting | Meaning |
|---|---|
| MCP address | The address you enter in Claude, ChatGPT or Copilot Studio as a connector |
| Consent, Longest consent | How long a connected app may work without new consent |
| Access token | How long a token is valid; the app renews it itself |

## Access rights

Only **atrion Administrator** sees the **API** and **MCP** apps. An API client only sees the mandates you release to it, and with **Read only** it cannot change anything. A connected app works with the rights of the person who connected it. atrion shows a client secret only once and stores it only encrypted. A new secret replaces the old one immediately. Deactivating a client deletes all its tokens.

**atrion Administrator** sees the calls through REST and MCP and the connections in the audit log, even without the rights of the [audit](../benutzer/administration/audit/audit_trail.md); only people with **Audit: Read** see the rest of the audit.
