---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Korrigiert Daten, Anteil oder Rolle einer Mitgliedschaft nachträglich, mit einem Pflichtvermerk."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Korrigiert Daten, Anteil oder Rolle einer Mitgliedschaft nachträglich, mit einem Pflichtvermerk.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `membership.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `correction_note` | string | ja | Warum die Daten korrigiert werden. |
| `date_end` | date oder null |  | Korrigiertes Ende; null macht sie wieder aktuell. |
| `date_start` | date oder null |  | Korrigierter Beginn; null: Niemand weiss, seit wann. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) oder null |  | Korrigierter Grund des Endes. |
| `role` | Wert: Id oder Code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Korrigierte Rolle: Id oder Code von atrion.master.membership.role. |
| `share` | object oder null |  | Korrigierter Anteil als Bruch; null entfernt ihn. |
