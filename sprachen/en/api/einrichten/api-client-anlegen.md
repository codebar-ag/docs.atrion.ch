---
description: "Create an API client in atrion: set access, mandates and validity, and generate the client secret for OAuth 2.0."
---

# Creating an API client

Give another program access to atrion, for example an accounting system or an import.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open the **API › API clients** app. The list shows all programs connected to atrion. Click **New**.

    ![Open the API › API clients app](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Give the client a **Name**, a **Short name** (lower-case letters, digits and hyphens) and describe what it is for. Choose the **Access** (**Read only** or read and write), which **Mandates** it sees or **All mandates**, until when it is valid (**Client valid until**) and under **OAuth scopes** whether it uses **REST**, **MCP** or **REST and MCP**. Under **Data are processed in** enter the country where the program processes personal data, and outside Switzerland the **Safeguard abroad**; both appear in the [information](../../benutzer/administration/datenschutz/auskunft-erteilen.md) given to a person. Save.

    ![Give the client a name, a short name and a description, and choose access, mandates and scopes](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Click **Generate client secret**. The window shows the **Client ID** and the **Client secret**. Copy the secret right away and pass it on securely: atrion shows it only this once.

    ![Click Generate client secret](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245808?dnt=1&title=0&byline=0&portrait=0" title="Video: Creating an API client" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- A client is valid for at most one year. 30 days before, atrion reminds the person responsible; afterwards it deactivates the client and deletes its tokens.
- **Deactivate** blocks a client immediately, and all its tokens are deleted.
- The program uses the client ID and client secret to get a token (OAuth 2.0, client credentials), see [Basics](../grundlagen.md). Fixed API keys no longer exist.
- If you close the window without copying the secret, generate a new one: atrion never stores it in readable form.
- When someone changes an API client, the audit shows it. What identifies a client cannot be changed after it is created.
- You generate the first client secret without being asked. A new one replaces the old one immediately, so atrion asks first.
- If you change the access or the scopes, or generate a new secret, the running tokens of the client end. The program then gets a new one.
- A deactivated client gets no client secret: restore it first.
- To take over data from a legacy system, you create an ordinary API client. The importer may do what its user may do: give the client's user the **atrion Administrator** role so that it can create managements and teams, start import runs and take over mandates in their previous state (create mandates that have already ended, activate, terminate and archive them). The importer checks this right before every run.
- In the atrion importer you enter both values in the **Target** step: client ID and client secret.
- The **Calls** button at the top of the client opens every request of the client in the audit log, see [Tracing API calls](api-protokolle.md).
