---
description: "atrion API ai_use_update (PATCH /ai_uses/{id}): Ändert Felder der KI-Verwendung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_update

`PATCH /api/atrion/v1/ai_uses/{id}`

Ändert Felder der KI-Verwendung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_use_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_use.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `provider` | Wert: Id oder Code |  | Provider |
| `model` | string |  | Eigenes Modell der Verwendung; leer: das Modell des Providers. |
| `daily_limit` | integer |  | Wie oft atrion den Provider höchstens pro Tag fragt, für eine Verwendung mit by_atrion. |
| `active` | boolean |  | Ein |
