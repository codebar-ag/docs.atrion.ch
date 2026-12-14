---
description: "The logs of the atrion interface: REST requests with time, client, person, call, status, result and duration."
---

# Tracing REST requests

See which programs sent which requests to atrion through the REST API.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **API › Logs**. Choose **REST requests**.

    ![Open API › Logs](../../assets/screenshots/api-protokolle/01-menue.png)

2. The list shows the last 7 days with timestamp, client, person, call, status, result and duration. The search field narrows it down further.

    ![The list shows the last 7 days with timestamp, client, person, call, status, result and duration](../../assets/screenshots/api-protokolle/02-rest.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245941?dnt=1&title=0&byline=0&portrait=0" title="Video: Tracing REST requests" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Remove the **Last 7 days** filter to see older requests.
- The logs contain no keys and no request contents.
- Calls from AI assistants are under [Tracing MCP calls](../../mcp/einrichten/mcp-protokolle.md).
- What people did in the interface is shown in the [audit](../../benutzer/administration/audit/audit-dashboard.md).
