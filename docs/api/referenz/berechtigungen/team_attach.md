---
description: "atrion API team_attach (POST /teams/{id}/attach): Ordnet ein Team einem Mandat oder einer Verwaltung zu: Seine Mitglieder sehen das Mandat oder jedes Mandat …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_attach

`POST /api/atrion/v1/teams/{id}/attach`

Ordnet ein Team einem Mandat oder einer Verwaltung zu: Seine Mitglieder sehen das Mandat oder jedes Mandat der Verwaltung. Schon zugeordnet: Es ändert sich nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_attach` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `team.attach` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `management_unit` | Wert: Id oder Code |  | Die Verwaltung mit allen ihren Mandaten: Id oder Code. Entweder dies oder mandate; nur atrion Administrator. |
| `mandate` | Wert: Id oder Code |  | Das Mandat: seine Id. Entweder dies oder management_unit. |
