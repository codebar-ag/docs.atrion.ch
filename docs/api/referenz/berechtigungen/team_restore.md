---
description: "atrion API team_restore (POST /teams/{id}/restore): Stellt ein archiviertes Team wieder her: Seine Mitglieder sehen die zugeordneten Mandate wieder."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_restore

`POST /api/atrion/v1/teams/{id}/restore`

Stellt ein archiviertes Team wieder her: Seine Mitglieder sehen die zugeordneten Mandate wieder. Ist es schon aktiv, ändert sich nichts. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_restore` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team.restore` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
