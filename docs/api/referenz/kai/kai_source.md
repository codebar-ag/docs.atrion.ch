---
description: "atrion API kai_source (POST /op/kai.source): Zeigt eine Quelle von Kai: woher sie stammt, ihr Datum, was sich seither im Gesetz geändert hat, und kurze …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_source

`POST /api/atrion/v1/op/kai.source`

Zeigt eine Quelle von Kai: woher sie stammt, ihr Datum, was sich seither im Gesetz geändert hat, und kurze Zitate ihrer Textstellen. Der ganze Text steht im Original.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_source` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.source` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | integer | ja | Nummer der Quelle. |
| `text` | string |  | Nur Textstellen mit diesen Wörtern. |
