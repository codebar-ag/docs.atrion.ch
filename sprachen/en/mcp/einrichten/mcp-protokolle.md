---
description: "Trace MCP calls in atrion: which AI assistant called which tool for which person, with result and duration."
---

# Tracing MCP calls

See which tools AI assistants called in atrion, for whom and with which result.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **MCP › Logs**.

    ![Open MCP › Logs](../../assets/screenshots/mcp-protokolle/01-menue.png)

2. Choose **MCP calls**. The list shows the last 7 days with timestamp, client, person, call (the tool), result and duration. Errors are red. The search field narrows it down further.

    ![Choose MCP calls](../../assets/screenshots/mcp-protokolle/02-aufrufe.png)

## Notes

- Remove the **Last 7 days** filter to see older calls.
- The logs contain no keys and no call contents.
- Under **Connections** you see when an assistant signed in.
