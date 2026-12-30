---
description: "View the history of a record in atrion: every change with person, channel, old and new value, plus events such as an activation."
---

# Viewing the history

See who changed what on a record and when, and what happened to it.

## Who can do this

Everyone who can see the record. You only see the fields you can also read in the form. All atrion records have the **History** tab, for example mandates, contacts, parties, properties and master data.

## Steps

1. Open the record and choose the **History** tab. The newest change is at the top. Every row shows when and by whom something was changed, over which **Channel** (for example the interface, the API or MCP), which **Field** with **Before** and **After**, and under **Triggered by** which other action caused the change. Events such as activating a mandate are in the history too.

    ![Open the record and choose the History tab](../../../assets/screenshots/verlauf-ansehen/01-verlauf.png)

## Notes

- A lease, a unit and a property also show what happened to what belongs to them: deposit, rent, guarantee, vacancy, target rent, ownership and documents. **Triggered by** then names the record. You only see what you may see elsewhere too.
- Below the changes, collapsed, are **System** (who created the record and when) and, on imported records, **Import** (legacy system and old number). A click opens them.
- Days and times are shown in the history as in the form, times in your time zone. Over REST and MCP (`record.history`) they come in ISO format.
- A change appears in the history about a minute after saving.
- If someone changes the same record several times in one step, there is one row with the first old and the last new value.
- The history comes from the [audit](../../administration/audit/audit_trail.md) and cannot be changed. Anyone with the **Audit: Read** right finds all entries under [Tracing changes](../../administration/audit/aenderungen-nachvollziehen.md).
