---
description: "Rate limits in atrion: limit how many requests over REST, MCP and OAuth are allowed per person, client or address."
---

# Rate limits

Decide how many requests a program or a person may send to atrion in a given time.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **API › Configuration › Rate limits** (the same list is under **MCP › Configuration › Rate limits**). Every row is a limit: for which interface, counted per person, API client or IP address, for reading or writing, how many requests are allowed and in which time window (in seconds). The **Active** switch turns it on or off.

    ![Open API › Configuration › Rate limits](../../assets/screenshots/rate-limits/01-liste.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245921?dnt=1&title=0&byline=0&portrait=0" title="Video: Rate limits" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- If a limit is exceeded, atrion briefly refuses further requests and tells the program when it can continue.
- A batch (`/batch`) counts as one request.
- If a program such as the importer needs more requests, create limits for its user only. They replace the general limits for it.
