---
description: "atrion API kai_ask (POST /op/kai.ask): Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung. Kai antwortet aus dem eigenen Fachwissen, den Daten von atrion, die die Person sieht, und dem Internet und nennt zu jeder Aussage die Quelle. Die Frage geht an den KI-Provider von Kai; sie bleibt bei der Person, die gefragt hat, und im Audit-Protokoll. Willst du selbst aus den Textstellen antworten, nimm kai.search.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_ask` |
| Recht | atrion_kai.group_kai |
| Art | schreibend |
| Operation | `kai.ask` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `conversation` | uuid |  | Gespräch, an das diese Frage anschliesst. |
| `text` | string | ja | Die Frage. |
