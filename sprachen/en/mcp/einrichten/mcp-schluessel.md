---
description: "Connect your own program to atrion through MCP without a login: generate a client secret and get a token through OAuth 2.0."
---

# Connecting your own program through MCP

Give your own program or agent access through MCP without a person signing in. The program signs in with OAuth 2.0 (client credentials).

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **API › API clients** and open the client that should get access, or create a new one, see [Creating an API client](../../api/einrichten/api-client-anlegen.md). Under **OAuth scopes** choose **MCP** or **REST and MCP**.

    ![Open API › API clients](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Click **Generate client secret**. Copy the **Client ID** and **Client secret** right away and pass them on securely: atrion shows the secret only this once.

    ![Click Generate client secret](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245996?dnt=1&title=0&byline=0&portrait=0" title="Video: Generating an MCP key" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- With the client ID and client secret the program gets a token at `/atrion/oauth/token` (`grant_type=client_credentials`, `scope=mcp`) and sends it with every call as `Authorization: Bearer <token>` to the [MCP address](mcp-einstellungen.md). When the token expires, it gets a new one, see [Basics](../../api/grundlagen.md).
- The token may do what the client may do: the same mandates and, with **Read only**, only the reading tools.
- You do not need an API client for Claude or ChatGPT. These assistants sign in with the person's login, see [Connecting Claude to atrion](claude-verbinden.md).
