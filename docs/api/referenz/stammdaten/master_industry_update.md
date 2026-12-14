---
description: "atrion API master_industry_update (PATCH /master_industries/{id}): Ändert Felder der Branche oder des Berufs."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_update

`PATCH /api/atrion/v1/master_industries/{id}`

Ändert Felder der Branche oder des Berufs. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_industry_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `master_industry.update` Version 1 |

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
