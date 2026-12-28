---
description: "atrion API target_rent_correct (POST /target_rents/{id}/correct): Korrigiert Daten oder Beträge eines falsch erfassten Soll-Mietzinses, mit einem Vermerk, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_correct

`POST /api/atrion/v1/target_rents/{id}/correct`

Korrigiert Daten oder Beträge eines falsch erfassten Soll-Mietzinses, mit einem Vermerk, der Pflicht ist. Für einen neuen Mietzins ab einem Tag target_rent.create verwenden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `target_rent_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `target_rent.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `components` | Liste von object |  | Die vollständige Liste der Komponenten, jede einmal. |
| `correction_note` | string | ja | Warum korrigiert wird. |
| `date_end` | date oder null |  | Korrigierter letzter Tag; null öffnet ihn wieder. |
| `date_start` | date |  | Korrigierter erster Tag. |
| `note` | string oder null |  | Korrigierte Bemerkung; null entfernt sie. |
