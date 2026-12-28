---
description: "atrion API contact_address_list (POST /op/contact.address_list): Lists tenants, owners and members with the recipient block of a letter (Swiss Post), as PDF …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_address_list

`POST /api/atrion/v1/op/contact.address_list`

Lists tenants, owners and members with the recipient block of a letter (Swiss Post), as PDF or CSV, for the mandates the user sees.

| Property | Value |
|---|---|
| MCP tool | `contact_address_list` |
| Right | atrion User |
| Type | reading |
| Operation | `contact.address_list` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Day the roles and addresses hold; default today. |
| `format` | string: `pdf`, `csv` |  | pdf, or csv with semicolons in UTF-8. |
| `mandate` | uuid |  | Only this mandate; default all the user sees. |
| `property` | uuid |  | Only this property. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner, or member: each member of a community that rents or owns; default all. |
