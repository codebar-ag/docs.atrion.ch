---
description: "atrion API property_create (POST /properties): Legt eine Liegenschaft an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_create

`POST /api/atrion/v1/properties`

Legt eine Liegenschaft an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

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
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `buildings` | Liste von object |  | Gebäude der neuen Liegenschaft, je wie building.create ohne property; fehlende Adressfelder kommen von der Liegenschaft. Ohne Gebäude wird eines mit der Adresse der Liegenschaft angelegt. |
| `mortgages` | Liste von object |  | Hypotheken, die dazukommen oder sich ändern: mit id geändert, ohne id neu; keine wird entfernt, eine zurückbezahlte Hypothek bekommt date_end. |
| `mandate` | Wert: Id oder Code | ja | Mandat, zu dem die Liegenschaft gehört: seine Id. Ändert nur im Entwurf. |
| `number` | string |  | Liegenschaftsnummer, eindeutig in der ganzen Instanz, z. B. 12; fehlt sie, wird sie aus der Nummernfolge vorgeschlagen. Kein «/», das Liegenschaft und Objekt trennt (12/101). |
| `name` | string |  | Name der Liegenschaft; fehlt er, «Strasse Nummer». |
| `street` | string | ja | Strasse. |
| `house_number` | string |  | Hausnummer. |
| `house_number_suffix` | string |  | Hausnummerzusatz, z. B. a in 12a. |
| `zip` | string | ja | PLZ. |
| `city` | string | ja | Ort; für die Schweiz die amtliche Ortschaft der Postleitzahl. |
| `country` | Wert: Id oder Code |  | Land: Id oder ISO-Code; Standard Schweiz. |
| `type` | Wert: Id oder Code (`residential`, `commercial`, `mixed`, `parking`, `land`) | ja | Art der Liegenschaft: Id oder Code von atrion.master.property.type. |
| `ownership_form` | Wert: Id oder Code (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Eigentumsform nach ZGB: Id oder Code von atrion.master.ownership.form (sole, co, joint, condominium, building_right). Fehlt sie, schlägt atrion sie aus den heutigen Eigentümern und der Mandatsart vor; null lässt sie neu vorschlagen. |
| `egrid` | string |  | Eidgenössischer Grundstücksidentifikator (EGRID): CH und 12 Ziffern; eindeutig. |
| `date_start` | date |  | Beginn der Verwaltung; Standard heute. |
| `vat_option_start` | date |  | Für die MWST optiert ab diesem Tag (Art. 22 MWSTG). |
| `vat_option_end` | date |  | Für die MWST optiert bis zu diesem Tag; leer, solange sie dauert. |
| `vat_option_art22` | boolean |  | Echte Option nach Art. 22 MWSTG («echt optiert» in Rimo R5); braucht vat_option_start. |
| `vat_option_full` | boolean |  | Die Option gilt für die ganze Liegenschaft: Vorsteueranteil 100 %; braucht vat_option_start. |
| `market_value` | number |  | Verkehrswert in der Währung des Mandats. |
| `tax_value` | number |  | Steuerwert in der Währung des Mandats. |
| `note` | string |  | Beschreibung (HTML). |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `lease_notice_dates` | string |  | Ortsübliche Kündigungstermine, z. B. 31.3., 30.9.; für neue Verträge vorgeschlagen anstelle der Termine der Vertragsart. |
