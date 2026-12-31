---
description: "atrion API kai_configuration (POST /op/kai.configuration): Zeigt die Konfiguration von Kai: das Modell, wer fragen darf, wessen Recht gilt, was Kai lesen …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configuration

`POST /api/atrion/v1/op/kai.configuration`

Zeigt die Konfiguration von Kai: das Modell, wer fragen darf, wessen Recht gilt, was Kai lesen darf und den Stand der Wissensdatei. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_configuration` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `kai.configuration` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
