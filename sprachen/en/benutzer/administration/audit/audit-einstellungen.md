---
description: "Configure the atrion audit: which changes, sign-ins, calls through API and MCP and read access are logged."
---

# Configuring the audit

Decide what the audit logs and what it does not.

## Who can do this

People with the **Audit: Administrator** right.

## Steps

1. Open **Audit › Configuration › Settings**. Under **1 What is logged** you choose changes, sign-ins, the scope in the interface, calls through **API and MCP**, cron runs and sensitive read access. Under **2 What is excluded** you leave out individual areas. Click **Save**.

    ![Open Audit › Configuration › Settings](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

## Notes

- Every change to these settings is itself logged as a critical event.
- Under **Configuration** you also find **Rules**, the **Queue** and **Partitions and size**.
