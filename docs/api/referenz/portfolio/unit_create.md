---
description: "atrion API unit_create (POST /units): Legt ein Objekt an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_create

`POST /api/atrion/v1/units`

Legt ein Objekt an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `admin_number` | string |  | Administrative Wohnungsnummer (GWR). |
| `ancillary_rooms` | Liste von object |  | Die vollständige Liste der Nebenräume; sie ersetzt die bisherigen. |
| `area_m2` | number |  | Vermietbare Fläche in m². |
| `building` | Wert: Id oder Code |  | Gebäude des Objekts: seine Id. Pflicht ausser bei Objektarten im Freien; hat die Liegenschaft genau ein Gebäude, wird dieses genommen. |
| `equipment` | Liste von Wert: Id oder Code (`dishwasher`, `washing_tower`, `balcony`, `terrace`, `garden_seating`, `lift`, `parquet`, `underfloor_heating`, `fireplace`, `wheelchair`) |  | Ausstattung, die vollständige Liste: Ids oder Codes von atrion.master.equipment, z. B. dishwasher. Filter: = Objekte, die es haben (mehrere Bedingungen: alle davon), in: mindestens eines davon. |
| `ewid` | integer |  | Eidgenössischer Wohnungsidentifikator (GWR), 1 bis 999, eindeutig im Gebäude; nur für Objektarten mit EWID. |
| `external_numbers` | Liste von object |  | Nummern zum Hinzufügen oder Ändern: mit Id geändert, ohne Id hinzugefügt. Eine neue Nummer beendet die offene Nummer derselben Art am Vortag; keine wird entfernt. |
| `fit_out_standard` | Wert: Id oder Code (`simple`, `average`, `upscale`, `luxury`) |  | Ausbaustandard: Id oder Code von atrion.master.fit.out.standard, z. B. upscale. |
| `floor` | Wert: Id oder Code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Stockwerk: Id oder Code von atrion.master.floor, z. B. og2. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `key_overrides` | Liste von object |  | Übersteuerungen, die dazukommen oder sich ändern: mit id geändert, ohne id neu. Eine neue Übersteuerung beendet die offene desselben Schlüssels am Vortag; keine wird entfernt. |
| `lease_name` | string |  | Name im Mietvertrag; Standard der Name. |
| `lease_note` | string |  | Was der Mietvertrag sonst noch nennt. |
| `name` | string |  | Name; fehlt er, wird er aus Art, Zimmern, Stockwerk und Lage vorgeschlagen. |
| `note` | string |  | Interne Bemerkung; nie im Mietvertrag oder in einem Brief. |
| `number` | string |  | Objektnummer, eindeutig in der Liegenschaft, z. B. 101; fehlt sie, die nächste freie Nummer. |
| `oto_id` | string |  | Id der Glasfaserdose (OTO): die offene externe Nummer der Art fibre_oto; setzen legt diese Nummer an oder ändert sie. |
| `physical_number` | string |  | Physische Wohnungsnummer (GWR). |
| `position` | string |  | Lage im Stockwerk, z. B. links. |
| `property` | Wert: Id oder Code | ja | Liegenschaft, zu der das Objekt gehört: ihre Id. Bleibt beim Objekt. |
| `room_height` | number |  | Raumhöhe in m. |
| `rooms` | number |  | Zimmer in Schritten von 0.5, z. B. 3.5. |
| `shared_use` | Liste von Wert: Id oder Code (`laundry`, `drying`, `bicycle`, `garden`, `hobby`, `roof_terrace`) |  | Räume und Flächen, die mit anderen geteilt werden, die vollständige Liste: Ids oder Codes von atrion.master.shared.facility, z. B. laundry. |
| `target_rent` | Liste von object |  | Wofür das Objekt vermietet werden soll, ab seinem ersten Tag: die vollständige Liste der Bestandteile mit einer Nettomiete über 0. Pflicht, ausser im Stockwerkeigentum und bei Eigennutzung (vacancy_reason own_use). Spätere Änderungen: target_rent.create. |
| `target_rent_start` | date |  | Erster Tag von target_rent; Standard ist der erste Tag des Objekts. Für ein Objekt, das älter ist als das, was über seinen Mietzins bekannt ist; spätestens heute. |
| `type` | Wert: Id oder Code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) | ja | Objektart: Id oder Code von atrion.master.unit.type. |
| `usage` | Wert: Id oder Code (`residential`, `commercial`, `mixed`) |  | Nutzung: Id oder Code von atrion.master.unit.usage; Standard aus der Objektart. |
| `vacancy_reason` | Wert: Id oder Code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Grund des heutigen Leerstands; beim Anlegen der Grund des ersten Leerstands: Id oder Code von atrion.master.vacancy.reason, Standard vacant (first_letting bei einem Neubau). |
| `value_quota` | number |  | Wertquote in Promille (Stockwerkeigentum). |
