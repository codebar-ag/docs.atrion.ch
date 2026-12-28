---
description: "atrion API batch (POST /batch): Run up to 500 operations"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

The entries run in order, each in its own savepoint: a failed entry does not stop the others. One result per entry. A rate limit counts the batch once. With an Idempotency-Key the same batch can be sent again: the entries that succeeded are not run twice, their results come back; the ones that failed are tried again, and what only reads is read again.

| Property | Value |
|---|---|
| MCP tool | REST only |
| Right | depends on the operation |
| Type | – |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `dry_run_session` | string |  | Only with dry_run: the same key in every batch of one test run. A later batch then finds as duplicates the contacts an earlier one would have created. |
| `entries` | List of object | yes |  |
