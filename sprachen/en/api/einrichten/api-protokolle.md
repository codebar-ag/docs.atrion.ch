---
description: "Trace the REST API calls of atrion: every request and every OAuth connection in the audit log, with client, person and result."
---

# Tracing API calls

See which programs sent which requests to atrion through the REST API and when they fetched a token.

## Who can do this

People with the **atrion Administrator** role. In the audit log they only see the calls over REST and MCP and the connections, not the rest of the audit.

## Steps

1. Open **Administration › Interfaces › API**. At the bottom of the **Overview** are the **Calls** and **Connections** buttons.

    ![Open Administration › Interfaces › API](../../assets/screenshots/api-protokolle/01-uebersicht.png)

2. Click **Calls**. atrion opens the audit log with the **REST calls** of the last 7 days: timestamp, address, result, person and channel. Errors are red. The search field narrows it down further.

    ![Click Calls](../../assets/screenshots/api-protokolle/02-aufrufe.png)

3. On the overview, click **Connections**. The list shows the last 30 days: when a program fetched a token, when a client was created or changed and when a person connected or disconnected an app.

    ![Click Connections](../../assets/screenshots/api-protokolle/03-verbindungen.png)

## Notes

- Remove the **Last 7 days** or **Last 30 days** filter to see older entries.
- The calls of a single program open with the **Calls** button at the top of its [API client](api-client-anlegen.md).
- The logs contain no tokens and no request contents.
- Calls from AI assistants are under [Tracing MCP calls](../../mcp/einrichten/mcp-protokolle.md).
- The list is part of the [audit](../../benutzer/administration/audit/aenderungen-nachvollziehen.md). Anyone with the **Audit: Read** right also finds there, under **Administration › Monitoring › Audit › Logs**, what people did in the interface.
