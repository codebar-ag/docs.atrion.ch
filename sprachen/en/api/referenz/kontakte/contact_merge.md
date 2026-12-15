---
description: "atrion API contact_merge (POST /contacts/{id}/merge): Merges duplicates into one contact with Odoo's merge: memberships, addresses, communications, bank …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_merge

`POST /api/atrion/v1/contacts/{id}/merge`

Merges duplicates into one contact with Odoo's merge: memberships, addresses, communications, bank accounts, mandates and history move to the contact that stays, the duplicates are deleted. Their numbers and import keys stay with it, so a later import run does not create them again. Refused while two of them are members of the same party at the same time. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `contact_merge` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `contact.merge` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `merge_ids` | List of integer | yes | Ids of the duplicates merged into it, one or two. They are deleted afterwards. |
