---
description: "atrion API import_run_start (POST /import_runs/start): Meldet den Import dieser Instanz vor dem ersten Datensatz an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/import_runs/start`

Meldet den Import dieser Instanz vor dem ersten Datensatz an. Ein zweiter Import wird abgelehnt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_start` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `import_run.start` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `importer_version` | string |  | Version des Programms, das importiert. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | ja | Vorsystem, aus dem die Daten kommen. |
