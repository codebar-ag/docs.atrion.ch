---
description: "atrion API record_tasks (POST /op/record.tasks): Open tasks and reminders of atrion with their due day: with resource and id those of one record, without …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_tasks

`POST /api/atrion/v1/op/record.tasks`

Open tasks and reminders of atrion with their due day: with resource and id those of one record, without them the tasks of the person who asks. Deadlines of leases are in lease.deadlines.

| Property | Value |
|---|---|
| MCP tool | `record_tasks` |
| Right | atrion User |
| Type | reading |
| Operation | `record.tasks` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_to` | date |  | Only tasks due on this day or before. |
| `id` | uuid |  | Id of the record. |
| `limit` | integer |  | Tasks at most, the most urgent first. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` |  | Only tasks for one record: what it is, with id. |
