---
description: "atrion API import_run_start (POST /op/import_run.start): Startet einen Lauf des atrion Importers und gibt seine Id zurück."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/op/import_run.start`

Startet einen Lauf des atrion Importers und gibt seine Id zurück. Bei jedem Stapel des Laufs mitsenden: Das Audit vermerkt sie bei jedem Schreiben, und import_run.revert findet die angelegten Datensätze. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_start` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `import_run.start` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string: `dry_run`, `import` | ja | dry_run, wenn die Stapel mit dry_run gesendet werden, import, wenn sie gespeichert werden. |
| `operator` | string |  | Name der Person, die den Import im Importer ausführt. Das Audit und der Lauf nennen sie; Benutzer des Laufs bleibt der technische Benutzer des Schlüssels. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | ja | Altsystem, aus dem die Daten kommen. |
