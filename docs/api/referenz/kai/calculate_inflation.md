---
description: "atrion API calculate_inflation (POST /op/calculate.inflation): Berechnet, wie stark ein nicht indexierter Nettomietzins zum Ausgleich der Teuerung steigen …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_inflation

`POST /api/atrion/v1/op/calculate.inflation`

Berechnet, wie stark ein nicht indexierter Nettomietzins zum Ausgleich der Teuerung steigen darf: höchstens um 40 Prozent des Anstiegs des Landesindex der Konsumentenpreise, den es aus dem Register nimmt. Das ist nur ein Faktor: Andere (Kosten, Teuerung, Frist, Formular, was frühere Änderungen offenliessen) sind nicht enthalten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `calculate_inflation` |
| Recht | atrion User |
| Art | lesend |
| Operation | `calculate.inflation` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `base_month` | date |  | Der Monat, dessen Index 100 Punkte ist, wie im Mietvertrag; Standard: eine Basis, die beide Monate haben. |
| `month_from` | date | ja | Ein beliebiger Tag des Monats, auf dessen Index der Mietzins beruht. |
| `month_to` | date | ja | Ein beliebiger Tag des Monats, dessen Index jetzt zählt. |
| `rent` | number | ja | Nettomietzins vor der Änderung in Franken, ohne Nebenkosten. |
