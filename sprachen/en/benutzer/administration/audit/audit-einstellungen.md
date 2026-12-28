---
description: "Configure the atrion audit: which changes, sign-ins, calls through API and MCP and read access are logged."
---

# Configuring the audit

Decide what the audit logs and what it does not.

## Who can do this

People with the **Audit: Administrator** right. Only someone who is also **Settings administrator** can change the access data of the timestamp service; while access data is stored, this also applies to its address. The administration account has both from the start.

## Steps

1. Open **Audit › Configuration › Settings**. Under **1 What is logged** you choose changes, sign-ins, the scope in the interface, calls through **API and MCP**, cron runs and sensitive read access. Under **2 What is excluded** you leave out individual areas. Click **Save**.

    ![Open Audit › Configuration › Settings](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251340?dnt=1&title=0&byline=0&portrait=0" title="Video: Configuring the audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Every change to these settings is itself logged as a critical event.
- The same settings are in the **Audit** area of Odoo's own settings. There you also need the **Settings administrator** right.
- Further down you set under **3 Masking of sensitive data** what the audit makes unrecognisable, and under **5 Integrity** the timestamp service. It only takes effect once your hosting partner has stored the service's certificate on the server.
- Under **4 Retention and size** you see how large the log is and how fast it grows. There is no retention period: entries are never deleted.
- The audit always logs changes to users, rights, keys, API clients, connected apps and AI providers, even when **Changes** is switched off or the person is listed under **Technical users**.
- Under **Configuration** you also find the **Rules** and the **Queue**. The rules with the source **In the code** come with atrion itself, for example for passwords and keys; they are locked and can neither be changed nor switched off.
