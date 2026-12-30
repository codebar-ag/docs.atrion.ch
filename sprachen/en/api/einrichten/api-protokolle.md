---
description: "Trace the REST API calls of atrion: every request and every OAuth connection in the audit log, with client, person and result."
---

# Tracing API calls

See which programs sent which requests to atrion through the REST API and when they fetched a token.

## Who can do this

People with the **atrion Administrator** role. In the audit log they only see the calls over REST and MCP and the connections, not the rest of the audit.

## Steps

1. Open the **API** app. At the bottom of the **Overview** are the **Calls** and **Connections** buttons.

    ![Open the API app](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Click **Calls**. atrion opens the audit log with the **REST calls** of the last 7 days: timestamp, operation, result, person and channel. The operation is in the **Text** column, for example `mandate.create`. Errors are red. Which program made the call is shown in the **Client** column, which you add with the icon at the right of the list header. The search field narrows it down further.

    ![Click Calls](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. On the overview, click **Connections**. The list shows the last 30 days: when a program fetched a token, when a client was created, changed or deactivated, when a person connected or disconnected an app, refused sign-ins, exceeded rate limits and dry runs.

    ![Click Connections](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Notes

- Remove the **Last 7 days** or **Last 30 days** filter to see older entries.
- The calls of a single program open with the **Calls** button at the top of its [API client](api-client-anlegen.md).
- The logs contain no tokens and no request contents. The address is in the **Detail** column, which you also add, and only as a pattern, without numbers and parameters.
- A dry run and a failed entry of a batch call leave no business events, because nothing was saved. The call itself is in the list, a dry run with the addition "(dry run)", for example `batch (dry run)`. With the **Dry run** and **Without dry runs** filters you show only them or hide them. A batch call as a dry run is also under **Connections** as **Dry run**, with the number of entries and errors.
- Events name a client and other records by their code or number, never by an internal database number.
- If a change to an API client, an OAuth client or a connected app cannot be logged, atrion refuses it.
- Entries are never deleted.
- A click on a row opens the call. What it changed and read, and what else happened in the same session, atrion shows only to people with the **Audit: Read** right.
- Calls from AI assistants are under [Tracing MCP calls](../../mcp/einrichten/mcp-protokolle.md).
- The list is part of the [audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Anyone with the **Audit: Read** right also finds there, under **Audit › Logs**, what people did in the interface.
