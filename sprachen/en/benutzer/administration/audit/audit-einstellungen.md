---
description: "Configure the atrion audit: which changes, sign-ins, calls through API and MCP and read access are logged."
---

# Configuring the audit

Decide what the audit logs and what it does not.

## Who can do this

People with the **Audit: Administrator** right. The administration account has it from the start.

## Steps

1. Open **Audit › Configuration › Settings**. Under **1 What is logged** you choose changes, sign-ins, the scope in the interface, calls through **API and MCP**, cron runs and sensitive read access. Under **2 What is excluded** you leave out individual areas. Click **Save**.

    ![Open Audit › Configuration › Settings](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251340?dnt=1&title=0&byline=0&portrait=0" title="Video: Configuring the audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Every change to these settings is itself logged as a critical event.
- Further down you set under **3 Masking of sensitive data** what the audit makes unrecognisable, under **4 Retention and size** how long it keeps entries, and under **5 Integrity** the timestamp service.
- Under **Configuration** you also find the **Rules** and the **Queue**. The rules with the source **In the code** come with atrion itself, for example for passwords and keys; they are locked and can neither be changed nor switched off.
