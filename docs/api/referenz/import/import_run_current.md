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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
