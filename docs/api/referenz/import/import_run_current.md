---
description: "atrion API import_run_current (POST /import_runs/current): Ob diese Instanz schon durch einen Import gefüllt wurde und durch welchen."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_current

`POST /api/atrion/v1/import_runs/current`

Ob diese Instanz schon durch einen Import gefüllt wurde und durch welchen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_current` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `import_run.current` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
