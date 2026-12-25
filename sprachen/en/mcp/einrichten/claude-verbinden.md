---
description: "Add atrion as a connector in Claude: enter the MCP address, sign in with your own atrion login and choose how long access lasts."
---

# Connecting Claude to atrion

Add atrion as a connector in Claude so that Claude can work with your mandates, parties and contacts.

## Who can do this

Everyone who is signed in. Claude may then do exactly what you may do in atrion.

## Steps

1. Copy the MCP address of your atrion instance, see [MCP settings](mcp-einstellungen.md). It ends in `/atrion/mcp`.

2. In Claude, open **Settings › Connectors** and choose **Add custom connector**. Enter a name, for example atrion, paste the MCP address and click **Add**, then **Connect**.

3. Claude opens atrion. Sign in if you have not yet. atrion asks whether Claude may access it. Choose how long access should last and click **Allow**.

    ![atrion asks whether Claude may access it](../../assets/screenshots/claude-verbinden/01-zustimmung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251225?dnt=1&title=0&byline=0&portrait=0" title="Video: Connecting Claude to atrion" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Claude registers itself the first time it connects. An administrator does not need to prepare anything, unless the registration of apps is limited or off, see [MCP settings](mcp-einstellungen.md). This is why atrion shows a self-registered app as «not verified by your administrator». Only allow it if you started the connection yourself and know the redirect address.
- In a Claude organisation, an administrator usually adds the connector for everyone. Each person then connects with their own atrion login.
- You can end the connection yourself under **My profile › Connected apps**, an administrator under [Connected apps](verbundene-apps.md).
- ChatGPT, Copilot Studio and other assistants with MCP connect the same way through the MCP address.
- In ChatGPT, enter the address under **Settings › Apps and Connectors › Create**, with OAuth as authentication. In Copilot Studio, choose **Tools › Add a tool › Model Context Protocol**, with OAuth 2.0 and dynamic discovery.
