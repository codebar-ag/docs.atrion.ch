---
description: "atrion API management_unit_create (POST /management_units): Legt eine Verwaltung an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_create

`POST /api/atrion/v1/management_units`

Legt eine Verwaltung an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `management_unit_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `management_unit.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `address_contact` | Wert: Id oder Code |  | Adresse und Absender der Briefe dieser Verwaltung. |
| `code` | string |  | Fester technischer Schlüssel; fehlt er, bekommt die Verwaltung die nächste freie Nummer (Startwert in den Einstellungen). |
| `import_date` | date-time |  | Importiert am |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `name` | string | ja | Name |
| `sequence` | integer |  | Reihenfolge |
| `teams` | Liste von Wert: Id oder Code |  | Die Teams, die für diese Verwaltung arbeiten. |
| `users` | Liste von Wert: Id oder Code |  | atrion User, die die Mandate dieser Verwaltung sehen. |
