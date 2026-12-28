---
description: "atrion API team_detach (POST /teams/{id}/detach): Löst ein Team von einem Mandat oder einer Verwaltung: Seine Mitglieder sehen es nicht mehr, ausser ein …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_detach

`POST /api/atrion/v1/teams/{id}/detach`

Löst ein Team von einem Mandat oder einer Verwaltung: Seine Mitglieder sehen es nicht mehr, ausser ein anderes Team oder eine andere Zuordnung erlaubt es. Nicht zugeordnet: Es ändert sich nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_detach` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `team.detach` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `management_unit` | Wert: Id oder Code |  | Die Verwaltung mit allen ihren Mandaten: Id oder Code. Entweder dies oder mandate; nur atrion Administrator. |
| `mandate` | Wert: Id oder Code |  | Das Mandat: seine Id. Entweder dies oder management_unit. |
