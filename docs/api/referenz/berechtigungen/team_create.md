---
description: "atrion API team_create (POST /teams): Legt ein Team an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Legt ein Team an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string |  | Fester Kurzschlüssel des Teams, z. B. seine Nummer in Rimo (``verwgebiet``). |
| `name` | string | ja | Name |
| `sequence` | integer |  | Reihenfolge |
| `responsible_user` | Wert: Id oder Code |  | Verantwortung |
| `clerk_user` | Wert: Id oder Code |  | Sachbearbeitung |
| `members` | Liste von Wert: Id oder Code |  | Mitglieder |
| `management_units` | Liste von Wert: Id oder Code |  | Die Verwaltungen, für die das Team arbeitet. |
| `phone` | string |  | Telefon |
| `email` | string |  | E-Mail |
