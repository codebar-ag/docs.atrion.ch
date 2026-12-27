---
description: "atrion API privacy_request_update (PATCH /privacy_requests/{id}): Ändert Felder des Datenschutzbegehrens."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_update

`PATCH /api/atrion/v1/privacy_requests/{id}`

Ändert Felder des Datenschutzbegehrens. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_update` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `privacy_request.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string: `access`, `rectification`, `erasure` |  | Was die Person verlangt: Auskunft oder die Berichtigung oder Löschung von Daten. |
| `contact` | Wert: Id oder Code |  | Der Kontakt, der das Begehren stellt, eine Person oder eine Firma. |
| `date_received` | date |  | Eingegangen am |
| `date_due` | date |  | 30 Tage nach dem Eingang; später nur, wenn es der Person mitgeteilt wurde. |
| `responsible` | Wert: Id oder Code |  | Erhält die fällige Aktivität. |
| `note` | string |  | Notiz |
