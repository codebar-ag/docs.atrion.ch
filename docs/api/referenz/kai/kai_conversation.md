---
description: "atrion API kai_conversation (POST /op/kai.conversation): Liest ein eigenes Gespräch der Person mit Kai: jede Frage mit ihrer Antwort, ihren Quellen, den …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_conversation

`POST /api/atrion/v1/op/kai.conversation`

Liest ein eigenes Gespräch der Person mit Kai: jede Frage mit ihrer Antwort, ihren Quellen, den Aussagen ohne Quelle und dem Kanton der Regeln. So kommt man auch zu einer Antwort, auf die nicht gewartet wurde.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_conversation` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.conversation` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ja | Id des Gesprächs. |
