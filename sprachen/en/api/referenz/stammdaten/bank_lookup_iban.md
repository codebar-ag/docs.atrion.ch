---
description: "atrion API bank_lookup_iban (POST /op/bank.lookup_iban): Finds the bank of a Swiss or Liechtenstein IBAN in the SIX bank master: the entry of its IID, the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_lookup_iban

`POST /api/atrion/v1/op/bank.lookup_iban`

Finds the bank of a Swiss or Liechtenstein IBAN in the SIX bank master: the entry of its IID, the bank whose details apply (the successor of a merged bank, the owner of a QR-IID) and a notice for QR-IBANs, merged, invalid and unknown banks. Changes nothing.

| Property | Value |
|---|---|
| MCP tool | `bank_lookup_iban` |
| Right | atrion User |
| Type | reading |
| Operation | `bank.lookup_iban` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `iban` | string | yes | IBAN or QR-IBAN, with or without spaces. |
