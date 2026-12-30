---
description: "atrion API kai_conversations (POST /op/kai.conversations): Listet die Gespräche der fragenden Person mit Kai, nie die von anderen."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversations

`POST /api/atrion/v1/op/kai.conversations`

Listet die Gespräche der fragenden Person mit Kai, nie die von anderen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_conversations` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.conversations` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `archived` | boolean |  | True: stattdessen die archivierten. |
| `limit` | integer |  | Höchstzahl Gespräche. |
| `offset` | integer |  | Gespräche, die übersprungen werden. |
| `text` | string |  | Wörter des Titels oder einer Frage. |
