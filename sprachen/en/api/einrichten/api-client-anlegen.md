---
description: "Create an API client in atrion: set access, mandates and validity and generate a key for REST or MCP."
---

# Creating an API client

Give another program access to atrion, for example an accounting system or an import.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open the **API › API clients** app. The list shows all programs connected to atrion. Click **New**.

    ![Open the API › API clients app](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Give the client a **Name**, a **Short name** (lower-case letters, digits and hyphens) and describe what it is for. Choose the **Access** (**Read only** or read and write), which **Mandates** it sees or **All mandates**, and until when it is **Valid**. Save.

    ![Give the client a name, a short name and a description](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Click **Generate key** (for REST) or **Generate MCP key** (for AI assistants). Copy the key straight away and pass it on securely: atrion shows it only this once.

    ![Click Generate key (for REST) or Generate MCP key (for AI assistants)](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245808?dnt=1&title=0&byline=0&portrait=0" title="Video: Creating an API client" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- A client is valid for at most one year. 30 days before, atrion reminds the person responsible; afterwards it deactivates the client and deletes its keys.
- **Deactivate** blocks a client immediately; all keys are deleted.
- To take over data from a legacy system, create an ordinary API client. The importer may do what its user may do: give the client's user the **atrion Administrator** role, so that it can create management units and teams, start import runs and take over mandates in their previous state (create mandates that have already ended, activate, terminate and archive them). The importer checks this right before every run.
- Under **Calls** you see every request of the client.
