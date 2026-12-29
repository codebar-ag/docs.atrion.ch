---
description: "Create an OAuth client in atrion so that apps such as Claude or ChatGPT can connect with a person's own atrion login."
---

# Creating an OAuth client

Allow people to connect an app with their own atrion login, for example Claude or ChatGPT.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **MCP › OAuth clients**. The list shows all apps that may connect. Click **New**.

    ![Open MCP › OAuth clients](../../assets/screenshots/oauth-client-anlegen/01-liste.png)

2. Enter the **Name** of the app, for example Claude, choose a **Template** or enter the app's **Redirect URIs**, and choose the **Scopes**. With **With secret** the app also receives a secret, which atrion shows once.

    ![Enter the name of the app, choose a template or enter the redirect URIs](../../assets/screenshots/oauth-client-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245843?dnt=1&title=0&byline=0&portrait=0" title="Video: Creating an OAuth client" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Many AI assistants register themselves the first time they connect. They then appear here with the origin **Automatic**.
- Whoever connects confirms the connection with their own login and then works with their own rights.
- You see which people are connected under [Connected apps](verbundene-apps.md).
- You create the secret with **Generate secret**. The first one comes without a question; a new one replaces the old one immediately, so atrion asks first. An archived client gets none: restore it first.
