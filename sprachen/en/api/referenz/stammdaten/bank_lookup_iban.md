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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `iban` | string | yes | IBAN or QR-IBAN, with or without spaces. |
