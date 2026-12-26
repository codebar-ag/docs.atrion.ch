---
description: "atrion API ownership_correct (POST /ownerships/{id}/correct): Korrigiert Anteil, Daten, Vermieter oder Endgrund eines falsch erfassten Eigentums, mit einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_correct

`POST /api/atrion/v1/ownerships/{id}/correct`

Korrigiert Anteil, Daten, Vermieter oder Endgrund eines falsch erfassten Eigentums, mit einer Pflichtnotiz. Die Regeln jedes Tages gelten weiterhin. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ownership_correct` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ownership.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `share` | number |  | Korrigierter Anteil. |
| `date_start` | date |  | Korrigierter Beginn. |
| `date_end` | date oder null |  | Korrigiertes Ende; null macht sie wieder aktuell. |
| `is_lessor` | boolean |  | Korrigierter Vermieter. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) oder null |  | Korrigierter Grund des Endes. |
| `correction_note` | string | ja | Warum korrigiert wird. |
