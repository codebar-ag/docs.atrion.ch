---
description: "atrion API record_tasks (POST /op/record.tasks): Offene Aufgaben und Erinnerungen von atrion mit ihrem Fälligkeitstag: mit resource und id die eines …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_tasks

`POST /api/atrion/v1/op/record.tasks`

Offene Aufgaben und Erinnerungen von atrion mit ihrem Fälligkeitstag: mit resource und id die eines Datensatzes, ohne sie die Aufgaben der fragenden Person. Fristen von Mietverträgen stehen in lease.deadlines.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `record_tasks` |
| Recht | atrion User |
| Art | lesend |
| Operation | `record.tasks` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_to` | date |  | Nur Aufgaben, die an diesem Tag oder früher fällig sind. |
| `id` | uuid |  | Id des Datensatzes. |
| `limit` | integer |  | Höchstzahl Aufgaben, die dringendsten zuerst. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` |  | Nur Aufgaben zu einem Datensatz: was er ist, zusammen mit id. |
