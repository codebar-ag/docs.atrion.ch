---
description: "atrion API building_update (PATCH /buildings/{id}): Ändert Felder des Gebäudes."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_update

`PATCH /api/atrion/v1/buildings/{id}`

Ändert Felder des Gebäudes. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `building_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `building.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `city` | string |  | Ort; fehlt er, von der Liegenschaft, für die Schweiz die amtliche Ortschaft. |
| `country` | Wert: Id oder Code |  | Land: Id oder ISO-Code; fehlt es, von der Liegenschaft. |
| `egid` | integer |  | Eidgenössischer Gebäudeidentifikator (GWR), 1 bis 999 999 999; eindeutig. |
| `floors_above` | integer |  | Geschosse über Boden. |
| `floors_below` | integer |  | Geschosse unter Boden. |
| `group` | string |  | Überbauung oder Block, zu dem das Gebäude gehört. |
| `house_number` | string |  | Hausnummer; fehlt sie, von der Liegenschaft. |
| `house_number_suffix` | string |  | Hausnummerzusatz, z. B. a in 12a; fehlt er, von der Liegenschaft. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `insurance_value` | number |  | Gebäudeversicherungswert in der Währung des Mandats. |
| `insurance_value_date` | date |  | Tag, ab dem der Versicherungswert gilt. |
| `name` | string |  | Name des Gebäudes; fehlt er, «Strasse Nummer». |
| `note` | string |  | Interne Bemerkung; nie im Mietvertrag oder in einem Brief. |
| `property` | Wert: Id oder Code |  | Liegenschaft, zu der das Gebäude gehört: ihre Id. Wechselt nur, solange die Liegenschaft im Entwurf ist. |
| `reason` | string |  | Warum die Stammdaten ändern. Pflicht, sobald der Datensatz kein Entwurf mehr ist und eines davon ändert: city, country, egid, house_number, house_number_suffix, property, street, zip. Gespeichert nur, wenn sich eines davon ändert. |
| `street` | string |  | Strasse; fehlt sie, von der Liegenschaft. |
| `volume_m3` | number |  | Volumen in m³ (SIA 416). |
| `year_built` | integer |  | Baujahr. |
| `year_renovated` | integer |  | Jahr der letzten Renovation. |
| `zip` | string |  | Postleitzahl; fehlt sie, von der Liegenschaft. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
