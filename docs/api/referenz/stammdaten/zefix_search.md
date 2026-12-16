---
description: "atrion API zefix_search (POST /op/zefix.search): Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID. Verwendet den in atrion gesetzten Zugang; ändert nichts. Um ein Unternehmen aus einem Eintrag zu aktualisieren, contact.update_from_zefix verwenden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `zefix_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `zefix.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `active_only` | boolean |  | Nur Einträge, die nicht gelöscht sind. |
| `query` | string | ja | Name (mindestens drei Zeichen, der Anfang des Namens) oder UID (CHE-123.456.789). |
