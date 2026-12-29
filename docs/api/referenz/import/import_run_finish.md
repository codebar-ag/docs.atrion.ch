---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Schliesst den Import nach dem letzten Datensatz ab, mit der Anzahl erstellter Datensätze."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Schliesst den Import nach dem letzten Datensatz ab, mit der Anzahl erstellter Datensätze.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_finish` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `import_run.finish` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `counts` | Objekt |  | Anzahl erstellter Datensätze je Art: ``{Art: Anzahl}``. |
