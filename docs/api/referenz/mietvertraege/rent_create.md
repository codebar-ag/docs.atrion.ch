---
description: "atrion API rent_create (POST /rents): Legt einen Mietzins an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_create

`POST /api/atrion/v1/rents`

Legt einen Mietzins an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `rent.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `ancillary_costs` | Liste von object |  | Die vollständige Liste der Nebenkosten, die der Mietvertrag nennt, jede einmal. Nur diese dürfen verrechnet werden. Hat der Mietvertrag eine Pauschale für alles und nennt nichts einzeln, steht dafür all_costs mit flat_rate. |
| `components` | Liste von object |  | Die vollständige Liste der Komponenten, jede einmal. |
| `cost_date` | date |  | Kostenstand: Bis zu diesem Tag deckt der Mietzins gestiegene Kosten. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `cost_date_possible` | date |  | Kostenstand, der möglich wäre, wo er abweicht. |
| `date_start` | date |  | Erster Tag; Standard heute, beim ersten Mietzins der Beginn des Vertrags. Der Mietzins davor endet am Tag davor. |
| `due_months` | Liste von integer |  | Monate, in denen der Mietzins fällig ist, z. B. 1, 4, 7 und 10 für jedes Quartal; null: jeden Monat. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `index_base_month` | date |  | Monat, dessen Index 100 Punkte beträgt. Ohne Angabe: die Basis, auf der das Bundesamt für Statistik den Index jenes Monats veröffentlicht hat. |
| `index_base_month_possible` | date |  | Basis des Index, der möglich wäre; ohne Angabe wie bei index_base_month. |
| `index_month` | date |  | Monat des Konsumentenpreisindex, auf dem der Mietzins beruht: ein beliebiger Tag davon, zurückgegeben als der erste. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `index_month_possible` | date |  | Monat des Index, der möglich wäre, wo er abweicht. |
| `index_value` | number |  | Index jenes Monats auf jener Basis; ohne Angabe: aus dem Register (price_index.search). 0: nicht bekannt. |
| `index_value_possible` | number |  | Index, der möglich wäre; ohne Angabe wie bei index_value. 0: derselbe. |
| `is_contested` | boolean |  | Ob die Mietpartei diesen Mietzins anficht. |
| `is_step` | boolean |  | Ob der Mietvertrag selbst diesen Mietzins im Voraus festlegt (Staffelmiete). True bei einem weiteren Mietzins, der im Entwurf des Vertrags erfasst wird, wenn nichts angegeben ist. |
| `lease` | Wert: Id oder Code | ja | Mietvertrag: seine Id. |
| `note` | string |  | Hinweis. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Warum dieser Mietzins gilt: initial (Anfangsmietzins), adjustment (Anpassung) oder correction (Korrektur); ohne Angabe vorgeschlagen. |
| `reference_rate` | number |  | Hypothekarischer Referenzzinssatz in Prozent, auf dem der Mietzins beruht, z. B. 1.25; 0: nicht bekannt. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `reference_rate_possible` | number |  | Referenzzinssatz, der möglich wäre, wo er abweicht; 0: derselbe. |
| `reservation` | string |  | Was die Vermieterschaft vorbehält, in Franken oder in Prozent des Mietzinses (Art. 18 VMWG). |
