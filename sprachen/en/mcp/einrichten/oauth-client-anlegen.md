---
description: "Create an OAuth client in atrion so that apps such as Claude or ChatGPT can connect with a person's own atrion login."
---

# Creating an OAuth client

Allow people to connect an app with their own atrion login, for example Claude or ChatGPT.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **Administration › Interfaces › MCP › OAuth clients**. The list shows all apps that may connect. Click **New**.

    ![Open Administration › Interfaces › MCP › OAuth clients](../../assets/screenshots/oauth-client-anlegen/01-liste.png)

2. Enter the **Name** of the app, for example Claude, choose a **Template** or enter the app's **Redirect URIs**, and choose the **Scopes**. With **With secret** the app also receives a secret, which atrion shows once.

    ![Enter the name of the app, choose a template or enter the redirect URIs](../../assets/screenshots/oauth-client-anlegen/02-formular.png)

## Notes

- Many AI assistants register themselves the first time they connect. They then appear here with the origin **Automatic**.
- Whoever connects confirms the connection with their own login and then works with their own rights.
- You see which people are connected under [Connected apps](verbundene-apps.md).
