---
description: "atrion API data_summary (POST /op/data.summary): Zählt Datensätze und summiert Beträge, insgesamt und nach Gruppe: leere Objekte je Liegenschaft, Mietzinse …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_summary

`POST /api/atrion/v1/op/data.summary`

Zählt Datensätze und summiert Beträge, insgesamt und nach Gruppe: leere Objekte je Liegenschaft, Mietzinse je Mandat, endende Mietverträge je Monat. Für jede Zahl über mehrere Datensätze zu verwenden, statt eine Liste zu zählen oder zu summieren. Nur Datensätze, die die Person sieht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_summary` |
| Recht | atrion User |
| Art | lesend |
| Operation | `data.summary` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `at` | date |  | Stichtag, wo die Suche der Ressource ihn kennt; rent und target_rent nehmen ohne Angabe heute. |
| `filter` | Liste von object |  | Bedingungen auf Feldern, dieselben wie bei der Suche dieser Ressource. |
| `group_by` | Liste von string |  | Bis zu zwei Felder; keines: alles in einer Zahl. Erlaubt: mandate: Gruppe nach type, state, management_unit, management_scope, vat_liable, date_start:month, date_start:year; property: Gruppe nach mandate, type, ownership_form, canton, municipality, city, state, date_start:month, date_start:year, Summe von market_value, tax_value; building: Gruppe nach mandate, property, canton, municipality, city, year_built, Summe von insurance_value, volume_m3; unit: Gruppe nach mandate, property, building, type, usage, floor, rooms, occupancy_state, vacancy_reason, fit_out_standard, Summe von area_m2; occupancy: Gruppe nach mandate, property, kind, vacancy_reason, counts_vacant, date_start:month, date_start:year, date_end:month, date_end:year; lease: Gruppe nach mandate, property, type, state, date_start:month, date_start:year, date_end:month, date_end:year, date_fixed_end:month, date_fixed_end:year; rent: Gruppe nach mandate, property, state, reason, Summe von net, charges, gross; target_rent: Gruppe nach mandate, property, Summe von net, charges, gross; lease_deposit: Gruppe nach mandate, property, type, state, institution, date_paid:month, date_paid:year, Summe von amount_agreed, amount_paid; lease_termination: Gruppe nach terminated_by, kind, reason, date_received:month, date_received:year, date_end:month, date_end:year. |
| `limit` | integer |  | Höchstzahl Gruppen, die grössten zuerst. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `occupancy`, `lease`, `rent`, `target_rent`, `lease_deposit`, `lease_termination` | ja | Was gezählt wird. |
| `sums` | Liste von string |  | Felder, die summiert werden. |
