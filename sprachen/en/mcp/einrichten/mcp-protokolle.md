---
description: "Trace MCP calls in atrion: which AI assistant accessed atrion for which person, in the audit log with the result."
---

# Tracing MCP calls

See which AI assistants accessed atrion over MCP, for whom and with which result.

## Who can do this

People with the **atrion Administrator** role. In the audit log they only see the calls over REST and MCP and the connections, not the rest of the audit.

## Steps

1. Open the **MCP** app. At the bottom of the **Overview** are the **Calls** and **Connections** buttons.

    ![Open the MCP app](../../assets/screenshots/mcp-protokolle/01-uebersicht.png)

2. Click **Calls**. atrion opens the audit log with the **MCP calls** of the last 7 days: timestamp, result, person and channel. Errors are red. The search field narrows it down further.

    ![Click Calls](../../assets/screenshots/mcp-protokolle/02-aufrufe.png)

## Notes

- Remove the **Last 7 days** filter to see older calls.
- **Connections** shows when an assistant signed in, when a person connected or disconnected an app and when a program fetched a token.
- Which tool a call used is shown in the **Client** and **Business operation** columns, which you add with the icon at the right of the list header.
- The logs contain no tokens and no call contents.
- A dry run and a failed call leave no business events, because nothing was saved. The call itself is in the list.
- If a change to an OAuth client or a connected app cannot be logged, atrion refuses it.
- Entries are never deleted.
