---
description: "atrion API kai_ask (POST /op/kai.ask): Asks Kai, the expert for Swiss real estate management."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Asks Kai, the expert for Swiss real estate management. It answers from its knowledge, the data of atrion the person sees, the house knowledge of the person's management units, the documentation of atrion and the internet, and names the source of every statement and the canton of a cantonal rule. The question goes to the AI provider of Kai; the person who asked and the audit log keep it. Once a conversation read documents, e-mails or other texts from outside, Kai no longer searches the internet for questions of a program. To answer yourself from the passages, use kai.search.

| Property | Value |
|---|---|
| MCP tool | `kai_ask` |
| Right | atrion_kai.group_kai |
| Type | writing |
| Operation | `kai.ask` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `about` | object |  | The record a new conversation is about: Kai reads it for every question, and the canton of its property counts. |
| `about.id` | uuid | yes | Id of the record. |
| `about.resource` | string: `lease`, `unit`, `property`, `contact` | yes | What the record is. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Whose cantonal rules count, for this conversation from now on. By default the canton of the property in about, else the one under Kai › Configuration. The canton of a property the question is about always counts before it. |
| `conversation` | uuid |  | Conversation this question follows on. |
| `country` | string: `CH` |  | Whose law counts. Without canton: all of the country, so Kai answers by federal law and says where it depends on the canton. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | BFS number of the municipality whose rules count, for this conversation from now on. The municipality of a property the question is about counts before it, one the question names is added. Without any no rule of a municipality counts. |
| `text` | string | yes | The question. |
| `wait` | boolean |  | True: the answer comes with this call, after up to two minutes. False: the call returns at once with the state waiting; read the answer with kai.conversation. |
