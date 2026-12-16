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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `business_uid` | string |  | UID, grenzt den Namensvergleich ein. |
| `date_of_birth` | date |  | Geburtsdatum, grenzt den Namensvergleich ein. |
| `member_ids` | Liste von Wert: Id oder Code |  | Ids von Kontakten: findet Gemeinschaften mit genau diesen aktuellen Mitgliedern. |
| `name` | string |  | Name einer Person oder Firma. |
| `zip` | string |  | PLZ, grenzt den Namensvergleich ein. |
