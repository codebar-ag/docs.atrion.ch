---
description: "atrion API membership_end (POST /memberships/{id}/end): Beendet eine Mitgliedschaft an einem Datum mit einem Grund, wahlweise mit einer Nachfolge."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_end

`POST /api/atrion/v1/memberships/{id}/end`

Beendet eine Mitgliedschaft an einem Datum mit einem Grund, wahlweise mit einer Nachfolge. Die Mitgliedschaft bleibt in der Geschichte.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `membership.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Mitgliedschaft. |
| `end_reason` | Wert: Id oder Code (`sale`, `death`, `divorce`, `left`, `other`) | ja | Warum sie endet: Id oder Code von atrion.master.membership.end.reason. |
| `successor` | object |  | Wer ab dem Tag nach date_end übernimmt. Nötig, wenn die Partei sonst unter ihr Minimum fällt: jede Partei behält mindestens ein Mitglied, eine Gemeinschaft so viele, wie ihre Art verlangt. |
| `successor.contact` | uuid | ja | Id des Kontakts, der übernimmt. |
| `successor.role` | Wert: Id oder Code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rolle: Id oder Code; Standard ist die Rolle der beendeten Mitgliedschaft. |
| `successor.share` | object oder null |  | Anteil als Bruch wie im Grundbuch, z. B. 1/3 oder 50/1000; höchstens das Ganze, 1/1. |
