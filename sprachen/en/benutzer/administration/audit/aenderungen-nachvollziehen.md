---
description: "Trace changes in atrion: in the audit log, see person, time, channel, record and old and new value for every change."
---

# Tracing changes

See for every change who changed which value, when, how and by which route, and search all other entries of the audit.

## Who can do this

People with the **Audit: Read** right. The administration account has it from the start.

## Steps

1. Open **Audit › Logs**. The list shows all entries of the last 7 days in one list: **Changes**, **Events** such as sign-ins, **Jobs** (runs of scheduled actions) and **Sensitive read access**. Every row has time, kind, text, result, person and **Channel**, for example the interface, the API, MCP or a scheduled action. With the filters in the search field you choose the kinds, the channel, the severity or the period, and you group by kind, person, model or day.

    ![Open Audit › Logs](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Open a change. The **Old/New** tab shows the old and the new value of every field, for linked records the name followed by the internal number in brackets. **Open record** takes you to the changed record, **Open request** to the request in which the change happened.

    ![Open a change](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

## Notes

- The list hides the **Requests** (every call in the interface and over the interfaces) at first, as they are most of the entries. Add them with the **Requests** filter. Calls through REST and MCP appear with the name of their operation, for example `mandate.create`; the route is in the **Detail** column, which you add with the icon at the right of the list header.
- A dry run through the interfaces has the addition "(dry run)", for example `batch (dry run)`, because it saved nothing. The **Dry run** and **Without dry runs** filters show only dry runs or hide them.
- If someone changes a record several times in one step, there is one change with the first old and the last new value. If the change was caused by another action, for example by creating a company, that action is shown under **Triggered by**.
- You also see the changes of a single record directly in its [History](../../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md) tab.
- Read access is logged without field values. If a request read records, its **Viewed** tab names them; otherwise there is no such tab. **Method** gives the name of the list that was read, for example `contact.address_list` for the address list. This also holds for programs that read over REST or MCP: there you also see the client and the operation. The audit never stores secrets such as passwords.
