---
description: "atrion API party_find_duplicates (POST /op/party.find_duplicates): Findet vor dem Anlegen mögliche Duplikate: Kontakte über den normalisierten Namen mit …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_find_duplicates

`POST /api/atrion/v1/op/party.find_duplicates`

Findet vor dem Anlegen mögliche Duplikate: Kontakte über den normalisierten Namen mit PLZ, Geburtsdatum oder UID, und Gemeinschaften mit denselben Mitgliedern.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_find_duplicates` |
| Recht | atrion User |
| Art | lesend |
| Operation | `party.find_duplicates` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `business_uid` | string |  | UID, grenzt den Namensvergleich ein. |
| `date_of_birth` | date |  | Geburtsdatum, grenzt den Namensvergleich ein. |
| `member_ids` | Liste von Wert: Id oder Code |  | Ids von Kontakten: findet Gemeinschaften mit genau diesen aktuellen Mitgliedern. |
| `name` | string |  | Name einer Person oder Firma. |
| `zip` | string |  | PLZ, grenzt den Namensvergleich ein. |
