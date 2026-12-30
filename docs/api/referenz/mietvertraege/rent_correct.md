---
description: "atrion API rent_correct (POST /rents/{id}/correct): Korrigiert einen falsch erfassten oder noch provisorischen Mietzins."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_correct

`POST /api/atrion/v1/rents/{id}/correct`

Korrigiert einen falsch erfassten oder noch provisorischen Mietzins. Für einen neuen Mietzins ab einem Tag rent.create verwenden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `rent.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `ancillary_costs` | Liste von object |  | Die vollständige Liste der Nebenkosten, die der Mietvertrag nennt, jede einmal. Nur diese dürfen verrechnet werden. Hat der Mietvertrag eine Pauschale für alles und nennt nichts einzeln, steht dafür all_costs mit flat_rate. |
| `components` | Liste von object |  | Die vollständige Liste der Komponenten, jede einmal. |
| `correction_note` | string | ja | Warum korrigiert wird. |
| `cost_date` | date oder null |  | Kostenstand: Bis zu diesem Tag deckt der Mietzins gestiegene Kosten. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `cost_date_possible` | date oder null |  | Kostenstand, der möglich wäre, wo er abweicht. |
| `date_start` | date |  | Korrigierter erster Tag; der Mietzins davor endet am Tag davor. |
| `due_months` | Liste von integer |  | Monate, in denen der Mietzins fällig ist, z. B. 1, 4, 7 und 10 für jedes Quartal; null: jeden Monat. |
| `index_base_month` | date oder null |  | Monat, dessen Index 100 Punkte beträgt. Ohne Angabe: die Basis, auf der das Bundesamt für Statistik den Index jenes Monats veröffentlicht hat. |
| `index_base_month_possible` | date oder null |  | Basis des Index, der möglich wäre; ohne Angabe wie bei index_base_month. |
| `index_month` | date oder null |  | Monat des Konsumentenpreisindex, auf dem der Mietzins beruht: ein beliebiger Tag davon, zurückgegeben als der erste. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `index_month_possible` | date oder null |  | Monat des Index, der möglich wäre, wo er abweicht. |
| `index_value` | number oder null |  | Index jenes Monats auf jener Basis; ohne Angabe: aus dem Register (price_index.search). 0: nicht bekannt. |
| `index_value_possible` | number oder null |  | Index, der möglich wäre; ohne Angabe wie bei index_value. 0: derselbe. |
| `is_contested` | boolean |  | Ob die Mietpartei diesen Mietzins anficht. |
| `is_step` | boolean |  | Ob der Mietvertrag selbst diesen Mietzins im Voraus festlegt (Staffelmiete). |
| `note` | string oder null |  | Korrigierte Bemerkung; null entfernt sie. |
| `reason` | string: `initial`, `adjustment`, `correction` |  | Warum dieser Mietzins gilt: initial (Anfangsmietzins), adjustment (Anpassung) oder correction (Korrektur). |
| `reference_rate` | number oder null |  | Hypothekarischer Referenzzinssatz in Prozent, auf dem der Mietzins beruht, z. B. 1.25; 0: nicht bekannt. Ohne Angabe beim ersten Mietzins: jener vom Tag des Vertrags; bei einem späteren: jener des Mietzinses davor. Wird bei einem importierten Mietzins nie vorgeschlagen. |
| `reference_rate_possible` | number oder null |  | Referenzzinssatz, der möglich wäre, wo er abweicht; 0: derselbe. |
| `reservation` | string oder null |  | Was die Vermieterschaft vorbehält, in Franken oder in Prozent des Mietzinses (Art. 18 VMWG). |
