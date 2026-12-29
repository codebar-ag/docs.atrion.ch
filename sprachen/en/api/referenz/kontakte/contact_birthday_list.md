---
description: "atrion API contact_birthday_list (POST /op/contact.birthday_list): Lists the birthdays of tenants, owners and members in a period, as PDF or CSV, for the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_birthday_list

`POST /api/atrion/v1/op/contact.birthday_list`

Lists the birthdays of tenants, owners and members in a period, as PDF or CSV, for the mandates the user sees. Only with the right to protected personal data.

| Property | Value |
|---|---|
| MCP tool | `contact_birthday_list` |
| Right | l10n_ch_person.group_personal_data |
| Type | reading |
| Operation | `contact.birthday_list` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_from` | date | yes | First day of the period. |
| `date_to` | date | yes | Last day of the period, at most a year later. |
| `format` | string: `pdf`, `csv` |  | pdf, or csv with semicolons in UTF-8. |
| `mandate` | uuid |  | Only this mandate; default all the user sees. |
| `property` | uuid |  | Only this property. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner, or member: each member of a community that rents or owns; default all. |
