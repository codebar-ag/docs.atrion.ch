---
description: "atrion API communication_normalize (POST /op/communication.normalize): Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# communication_normalize

`POST /api/atrion/v1/op/communication.normalize`

Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim Speichern eines Kontakts ablegt: Nummern in E.164 nach dem Land, E-Mail-Adressen in Kleinbuchstaben. Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `communication_normalize` |
| Recht | atrion User |
| Art | lesend |
| Operation | `communication.normalize` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `items` | Liste von object | ja | Die Werte, höchstens 500. |
