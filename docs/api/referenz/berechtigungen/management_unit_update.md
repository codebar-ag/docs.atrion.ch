---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Ändert Felder der Verwaltung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Ändert Felder der Verwaltung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `management_unit_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `management_unit.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string |  | Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `name` | string |  | Name |
| `sequence` | integer |  | Reihenfolge |
| `address_contact` | Wert: Id oder Code |  | Adresse und Absender der Briefe dieser Verwaltung. |
| `users` | Liste von Wert: Id oder Code |  | atrion User, die die Mandate dieser Verwaltung sehen. |
| `teams` | Liste von Wert: Id oder Code |  | Die Teams, die für diese Verwaltung arbeiten. |
