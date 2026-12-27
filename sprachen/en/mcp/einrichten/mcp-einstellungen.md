---
description: "The MCP settings in atrion: copy the MCP address for Claude, ChatGPT or Copilot Studio and decide how long connections last."
---

# MCP settings

Find the address you enter in Claude, ChatGPT or Copilot Studio as a connector, and decide how long a connection lasts.

## Who can do this

People with the **atrion Administrator** role and access to the settings.

## Steps

1. Open **MCP › Configuration › Settings**. The **MCP address** is under **MCP server**. The icon next to it copies it. Under **OAuth** you set how long a consent lasts (**Consent**, at most **Longest consent**) and how long an access token is valid. Under **Registration of apps** you decide whether apps such as Claude or ChatGPT may register themselves: **Every app**, **Only apps with a listed redirect host** (then enter the allowed hosts, for example `claude.ai, chatgpt.com`) or **Off**. Save.

    ![Open MCP › Configuration › Settings](../../assets/screenshots/mcp-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245976?dnt=1&title=0&byline=0&portrait=0" title="Video: MCP settings" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- The address is always the address of your instance with `/atrion/mcp` at the end, for example `https://kunde.atrion.ch/atrion/mcp`.
- Pass the address on to everyone who wants to connect an AI assistant, see [Connecting Claude to atrion](claude-verbinden.md).
- When the consent expires, the person signs in again in the assistant.
- With **Off**, only the OAuth clients an administrator added connect, see [Creating an OAuth client](oauth-client-anlegen.md). Apps that registered before keep working.
- An app that registered itself is shown on the consent page as «not verified by your administrator», with the day it registered and the address it sends the person back to.
- The audit logs every change to these settings.
