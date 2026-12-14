---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrects dates, share or role of a membership afterwards, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrects dates, share or role of a membership afterwards, with a required note. Only atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_correct` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `membership.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_start` | date |  | Corrected start. |
| `date_end` | date oder null |  | Corrected end; null makes it current again. |
| `share` | number oder null |  | Corrected share. |
| `role` | Wert: Id oder Code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `member`) |  | Corrected role: id or code of atrion.master.membership.role. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) oder null |  | Corrected end reason. |
| `correction_note` | string | ja | Why the data is corrected. |
