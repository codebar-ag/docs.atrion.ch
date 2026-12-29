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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `buildings` | Liste von object |  | Gebäude der neuen Liegenschaft, je wie building.create ohne property; fehlende Adressfelder kommen von der Liegenschaft. Ohne Gebäude wird eines mit der Adresse der Liegenschaft angelegt. |
| `city` | string | ja | Ort; für die Schweiz die amtliche Ortschaft der Postleitzahl. |
| `country` | Wert: Id oder Code |  | Land: Id oder ISO-Code; Standard Schweiz. |
| `date_start` | date |  | Beginn der Bewirtschaftung; Standard heute. |
| `egrid` | string |  | Eidgenössischer Grundstücksidentifikator (EGRID): CH und 12 Ziffern; eindeutig. |
| `house_number` | string |  | Hausnummer. |
| `house_number_suffix` | string |  | Hausnummerzusatz, z. B. a in 12a. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `lease_notice_dates` | Liste von string |  | Ortsübliche Kündigungstermine als MM-TT, z. B. 03-31 und 09-30; für neue Verträge vorgeschlagen anstelle der Termine der Vertragsart; null, wenn es keine gibt. |
| `mandate` | Wert: Id oder Code | ja | Mandat, zu dem die Liegenschaft gehört: seine Id. Ändert nur im Entwurf. |
| `market_value` | number |  | Verkehrswert in der Währung des Mandats. |
| `mortgages` | Liste von object |  | Hypotheken, die dazukommen oder sich ändern: mit id geändert, ohne id neu; keine wird entfernt, eine zurückbezahlte Hypothek bekommt date_end. |
| `name` | string |  | Name der Liegenschaft; fehlt er, «Strasse Nummer». |
| `note` | string |  | Beschreibung (HTML). |
| `number` | string |  | Liegenschaftsnummer, eindeutig in der ganzen Instanz, z. B. 12; fehlt sie, wird sie aus der Nummernfolge vorgeschlagen. Kein «/», das Liegenschaft und Objekt trennt (12/101). |
| `ownership_form` | Wert: Id oder Code (`sole`, `co`, `joint`, `condominium`, `building_right`) |  | Eigentumsform nach ZGB: Id oder Code von atrion.master.ownership.form (sole, co, joint, condominium, building_right). Fehlt sie, schlägt atrion sie aus den heutigen Eigentümern und der Mandatsart vor; null lässt sie neu vorschlagen. |
| `street` | string | ja | Strasse. |
| `tax_value` | number |  | Steuerwert in der Währung des Mandats. |
| `type` | Wert: Id oder Code (`residential`, `commercial`, `mixed`, `parking`, `land`) | ja | Art der Liegenschaft: Id oder Code von atrion.master.property.type. |
| `vat_option_art22` | boolean |  | Echte Option nach Art. 22 MWSTG («echt optiert» in Rimo R5); braucht vat_option_start. |
| `vat_option_end` | date |  | Für die MWST optiert bis zu diesem Tag; leer, solange sie dauert. |
| `vat_option_full` | boolean |  | Die Option gilt für die ganze Liegenschaft: Vorsteueranteil 100 %; braucht vat_option_start. |
| `vat_option_start` | date |  | Für die MWST optiert ab diesem Tag (Art. 22 MWSTG). |
| `zip` | string | ja | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
