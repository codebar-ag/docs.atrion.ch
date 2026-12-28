---
description: "atrion API rent_set_definitive (POST /rents/{id}/set_definitive): Setzt einen provisorischen Mietzins auf definitiv."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_set_definitive

`POST /api/atrion/v1/rents/{id}/set_definitive`

Setzt einen provisorischen Mietzins auf definitiv. Die Nebenkosten müssen dann einzeln genannt sein; danach ändert der Mietzins nur noch mit einem Vermerk zum Grund (rent.correct).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_set_definitive` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `rent.set_definitive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
