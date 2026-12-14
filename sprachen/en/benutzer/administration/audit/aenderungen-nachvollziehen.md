---
description: "Trace changes in atrion: in the audit log, see person, time, record and old and new value for every change."
---

# Tracing changes

See for every change who changed which value, when and how.

## Who can do this

People with the **Audit: Read** right. The administration account has it from the start.

## Steps

1. Open **Audit › Logs › Changes**. Every row is a change with time, person, record and type.

    ![Open Audit › Logs › Changes](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Open a change. The **Old/New** tab shows the old and the new value of every field. **Open record** takes you to the changed record, **Open request** to the request in which the change happened.

    ![Open a change](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251273?dnt=1&title=0&byline=0&portrait=0" title="Video: Tracing changes" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Under **Logs** you also find **Requests** (every call), **Events** (sign-ins, security and business events), **Sensitive read access** and the **Job log** of the scheduled actions.
- Read access is logged without field values. The audit never stores secrets such as passwords.
