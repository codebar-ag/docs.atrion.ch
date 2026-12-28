---
description: "atrion API quality_check_run (POST /quality_checks/{id}/run): Runs a data check, also one that is switched off."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_run

`POST /api/atrion/v1/quality_checks/{id}/run`

Runs a data check, also one that is switched off. Its findings are in quality_finding.search afterwards; an error stays in last_error of the check. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `quality_check_run` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `quality_check.run` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `background` | boolean |  | Run within the next minutes; run_requested is true until then. False: run now and answer when it is done; a check that asks a register online runs in the background all the same. |
