---
description: "atrion API kai_sources (POST /op/kai.sources): Listet die Quellen im Fachwissen von Kai mit Art, Thema und Datum auf, die neusten zuerst, und wie viele es …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_sources

`POST /api/atrion/v1/op/kai.sources`

Listet die Quellen im Fachwissen von Kai mit Art, Thema und Datum auf, die neusten zuerst, und wie viele es je Art und Thema gibt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_sources` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.sources` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string |  | Nur Quellen dieser Art: ihr Code aus kinds. |
| `limit` | integer |  | Höchste Anzahl Quellen. |
| `offset` | integer |  | Anzahl Quellen, die übersprungen werden. |
| `text` | string |  | Wörter aus Titel, Thema oder Autor. |
| `topic` | string |  | Nur Quellen zu diesem Thema: sein Code aus topics. |
