---
description: "atrion API property_update (PATCH /properties/{id}): Changes fields of a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_update

`PATCH /api/atrion/v1/properties/{id}`

Changes fields of a property. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `property.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `city` | string |  | Place; for Switzerland the official locality of the postcode. |
| `country` | Wert: Id oder Code |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Beginn der Verwaltung; Standard heute. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | Hausnummer. |
| `mandate` | Wert: Id oder Code |  | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `street` | string |  | Strasse. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Wert: Id oder Code (`residential`, `commercial`, `mixed`, `parking`, `land`) |  | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string |  | PLZ. |
