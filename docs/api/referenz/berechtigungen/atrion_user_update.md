---
description: "atrion API atrion_user_update (PATCH /atrion_users/{id}): Ändert Felder des Benutzers."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_update

`PATCH /api/atrion/v1/atrion_users/{id}`

Ändert Felder des Benutzers. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `atrion_user_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `atrion_user.update` Version 1 |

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
| `management_units` | Liste von Wert: Id oder Code |  | Ein atrion User sieht nur die Mandate dieser Verwaltungen. |
| `teams` | Liste von Wert: Id oder Code |  | Die Teams, in denen der Benutzer Mitglied ist. |
