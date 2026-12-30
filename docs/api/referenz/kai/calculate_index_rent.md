---
description: "atrion API calculate_index_rent (POST /op/calculate.index_rent): Berechnet einen indexierten Mietzins für einen neuen Stand des Landesindex der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_index_rent

`POST /api/atrion/v1/op/calculate.index_rent`

Berechnet einen indexierten Mietzins für einen neuen Stand des Landesindex der Konsumentenpreise, den es aus dem Register nimmt. Nur für einen Mietvertrag, der das vereinbart und die Vermieterschaft mindestens fünf Jahre bindet; was der Vertrag zu Schwelle oder Anteil sagt, geht vor.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `calculate_index_rent` |
| Recht | atrion User |
| Art | lesend |
| Operation | `calculate.index_rent` Version 1 |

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
