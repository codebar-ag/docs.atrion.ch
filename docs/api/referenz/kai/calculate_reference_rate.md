---
description: "atrion API calculate_reference_rate (POST /op/calculate.reference_rate): Berechnet, wie stark ein Nettomietzins steigen darf oder sinken muss, wenn sich der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_reference_rate

`POST /api/atrion/v1/op/calculate.reference_rate`

Berechnet, wie stark ein Nettomietzins steigen darf oder sinken muss, wenn sich der hypothekarische Referenzzinssatz um einen Schritt von 0.25 Prozentpunkten verändert hat. Für mehr als einen Schritt nennt keine amtliche Quelle die Sätze: Der Aufruf wird abgelehnt, und das ist so mitzuteilen. Das ist nur ein Faktor: Andere (Kosten, Teuerung, Frist, Formular, was frühere Änderungen offenliessen) sind nicht enthalten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `calculate_reference_rate` |
| Recht | atrion User |
| Art | lesend |
| Operation | `calculate.reference_rate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `rate_from` | number | ja | Referenzzinssatz, auf dem der Mietzins beruht, in Prozent. |
| `rate_to` | number | ja | Referenzzinssatz jetzt, in Prozent. |
| `rent` | number | ja | Nettomietzins vor der Änderung in Franken, ohne Nebenkosten. |
