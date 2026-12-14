---
modul: atrion_api
version: 20.0.1.0.0
quelle: 2181594
description: "The atrion API app: connect programs over REST and AI assistants such as Claude or ChatGPT over MCP to atrion securely."
---

# atrion API

Connects other programs over REST and AI assistants such as Claude, ChatGPT or Copilot Studio over MCP to atrion.

## Purpose

Every function of atrion is also available as an interface: for an accounting system, an import from a legacy system or an AI assistant that searches mandates or creates contacts on your behalf. You decide who has access, what they see and how much they may ask, and you see every request in the log.

| Way | For whom |
|---|---|
| **API client** with key | Programs that work on their own, for example a nightly export or an import |
| **OAuth** | Apps such as Claude or ChatGPT that a person connects with their own login and that work with that person's rights |

## Installation

Search for *atrion API* under **Apps** and install it. It depends on [atrion](../benutzer/verwaltung/atrion.md). It is step 4 of the [setup](../installation/index.md). Afterwards the **API** and **MCP** apps appear on the home page.

## Features

| Feature | Where |
|---|---|
| [Creating an API client](einrichten/api-client-anlegen.md) | **API › API clients** |
| [Rate limits](einrichten/rate-limits.md) | **API › Rate limits** |
| [Tracing REST requests](einrichten/api-protokolle.md) | **API › Logs › REST requests** |
| [API settings](einrichten/api-einstellungen.md) | **API › Settings** |
| [Connecting Claude to atrion](../mcp/einrichten/claude-verbinden.md) | in Claude: **Settings › Connectors** |
| [MCP settings](../mcp/einrichten/mcp-einstellungen.md) | **MCP › Settings** |
| [Creating an OAuth client](../mcp/einrichten/oauth-client-anlegen.md) | **MCP › OAuth clients** |
| [Generating an MCP key](../mcp/einrichten/mcp-schluessel.md) | **API › API clients** |
| [Connected apps](../mcp/einrichten/verbundene-apps.md) | **MCP › Connected apps** |
| [MCP tools](../mcp/einrichten/mcp-werkzeuge.md) | **MCP › MCP tools** |
| [Tracing MCP calls](../mcp/einrichten/mcp-protokolle.md) | **MCP › Logs › MCP calls** |

Technical details are in the [API documentation](grundlagen.md) and the [MCP documentation](../mcp/mcp-server.md).

**Import from a legacy system.** An API client with the **Import** tick takes over data from a legacy system. It may take over mandates in their previous state: create a mandate that has already ended directly as terminated, and activate, terminate and archive mandates. This only works through the import channel and only for an active import client, never through the normal interface or the user interface.

## Settings

Under **API › Settings** (REST API):

| Setting | Meaning |
|---|---|
| OpenAPI | The description of the REST interface |
| Client credentials token | How long a program's token is valid |
| Rate limits | Leads to the list of limits |

Under **MCP › Settings**:

| Setting | Meaning |
|---|---|
| MCP address | The address you enter in Claude, ChatGPT or Copilot Studio as a connector |
| Consent, Longest consent | How long a connected app may work without new consent |
| Access token | How long a token is valid; the app renews it itself |

## Access rights

Only **atrion Administrator** sees the **API** and **MCP** apps. An API client only sees the mandates you release to it, and with **Read only** it cannot change anything. A connected app works with the rights of the person who connected it. atrion shows keys and secrets only once and stores them only encrypted.
