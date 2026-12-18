---
description: "atrion API property_create (POST /properties): Creates a property."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_create

`POST /api/atrion/v1/properties`

Creates a property. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `property.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `buildings` | Liste von object |  | Buildings of the new property, each like building.create without property; address fields left out come from the property. Without buildings, one with the address of the property is created. |
| `city` | string | ja | Place; for Switzerland the official locality of the postcode. |
| `country` | Wert: Id oder Code |  | Country: id or ISO code; default Switzerland. |
| `date_start` | date |  | Beginn der Verwaltung; Standard heute. |
| `egrid` | string |  | Federal land register id of the plot (EGRID): CH and 12 digits; unique. |
| `house_number` | string |  | Hausnummer. |
| `import_date` | date-time |  | Importiert am |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `mandate` | Wert: Id oder Code | ja | Mandate the property belongs to: its id. Changes only in draft. |
| `market_value` | number |  | Market value in the currency of the mandate. |
| `name` | string |  | Name of the property; «street number» when left out. |
| `note` | string |  | Description (HTML). |
| `number` | string |  | Property number, unique in the whole instance, e.g. 12; proposed from the sequence when left out. No «/», which separates property and unit (12/101). |
| `street` | string | ja | Strasse. |
| `tax_value` | number |  | Tax value in the currency of the mandate. |
| `type` | Wert: Id oder Code (`residential`, `commercial`, `mixed`, `parking`, `land`) | ja | Kind of property: id or code of atrion.master.property.type. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act). |
| `zip` | string | ja | PLZ. |
