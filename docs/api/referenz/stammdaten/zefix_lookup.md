---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

Die Angaben eines ZEFIX-Eintrags nach seiner UID, mit der Rechtsdomiziladresse. Verwendet den in atrion gesetzten Zugang; ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `zefix_lookup` |
| Recht | atrion User |
| Art | lesend |
| Operation | `zefix.lookup` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `uid` | string | ja | UID, CHE-123.456.789. |
