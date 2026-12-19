---
description: "The MCP settings in atrion: copy the MCP address for Claude, ChatGPT or Copilot Studio and decide how long connections last."
---

# MCP settings

Find the address you enter in Claude, ChatGPT or Copilot Studio as a connector, and decide how long a connection lasts.

## Who can do this

People with the **atrion Administrator** role and access to the settings.

## Steps

1. Open **MCP › Configuration › Settings**. The **MCP address** is under **MCP server**. The icon next to it copies it. Under **OAuth** you set how long a consent lasts (**Consent**, at most **Longest consent**) and how long an access token is valid. Save.

    ![Open MCP › Configuration › Settings](../../assets/screenshots/mcp-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245976?dnt=1&title=0&byline=0&portrait=0" title="Video: MCP settings" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- The address is always the address of your instance with `/atrion/mcp` at the end, for example `https://kunde.atrion.ch/atrion/mcp`.
- Pass the address on to everyone who wants to connect an AI assistant, see [Connecting Claude to atrion](claude-verbinden.md).
- When the consent expires, the person signs in again in the assistant.
- The audit logs every change to these settings.
