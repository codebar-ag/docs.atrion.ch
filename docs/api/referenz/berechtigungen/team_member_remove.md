---
description: "atrion API team_member_remove (POST /team_members/{id}/remove): Nimmt eine Person aus einem Team: Der Zugriff auf die Mandate des Teams endet sofort, ausser …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_member_remove

`POST /api/atrion/v1/team_members/{id}/remove`

Nimmt eine Person aus einem Team: Der Zugriff auf die Mandate des Teams endet sofort, ausser ein anderes Team erlaubt ihn. Die Mitgliedschaft bleibt im Verlauf. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_member_remove` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team_member.remove` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
