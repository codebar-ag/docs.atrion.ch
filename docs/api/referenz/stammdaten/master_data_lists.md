---
description: "atrion API master_data_lists (POST /op/master_data.lists): Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_data_lists

`POST /api/atrion/v1/op/master_data.lists`

Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen. Der Importer prüft seine Code-Zuordnungen daran.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `master_data_lists` |
| Recht | atrion User |
| Art | lesend |
| Operation | `master_data.lists` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
