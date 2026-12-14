---
description: "Generate an MCP key in atrion so that your own program or an AI assistant can access atrion through MCP without a login."
---

# Generating an MCP key

Give your own program or agent access through MCP without a person signing in.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **API › API clients** and open the client that should get access, or create a new one, see [Creating an API client](../../api/einrichten/api-client-anlegen.md).

    ![Open API › API clients](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Click **Generate MCP key**. Copy the key straight away and pass it on securely: atrion shows it only this once.

    ![Click Generate MCP key](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245996?dnt=1&title=0&byline=0&portrait=0" title="Video: Generating an MCP key" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- The program sends the key with every call as `Authorization: Bearer <key>` to the [MCP address](mcp-einstellungen.md).
- The key may do what the client may: the same mandates and, with **Read only**, only the reading tools.
- You do not need a key for Claude or ChatGPT. These assistants sign in with the person's login, see [Connecting Claude to atrion](claude-verbinden.md).
