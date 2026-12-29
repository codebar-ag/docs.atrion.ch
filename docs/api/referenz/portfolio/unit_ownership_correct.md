---
description: "atrion API unit_ownership_correct (POST /unit_ownerships/{id}/correct): Korrigiert bei einem falsch erfassten Eigentum an einem Objekt Anteil, Daten, Grund …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_correct

`POST /api/atrion/v1/unit_ownerships/{id}/correct`

Korrigiert bei einem falsch erfassten Eigentum an einem Objekt Anteil, Daten, Grund des Endes oder ob die Eigentümerschaft selbst darin wohnt, mit einer Pflichtnotiz. Die Regeln jedes Tages gelten weiterhin.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_ownership_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit_ownership.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `correction_note` | string | ja | Warum korrigiert wird. |
| `date_end` | date oder null |  | Korrigiertes Ende; null macht sie wieder aktuell. |
| `date_start` | date |  | Korrigierter Beginn. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) oder null |  | Korrigierter Grund des Endes. |
| `owner_occupied` | boolean |  | Korrigiert: ob die Eigentümerschaft im Objekt wohnt. |
| `share` | object |  | Korrigierter Anteil als Bruch. |
| `share.denominator` | integer | ja | Untere Zahl, z. B. 3. |
| `share.numerator` | integer | ja | Obere Zahl, z. B. 1. |
