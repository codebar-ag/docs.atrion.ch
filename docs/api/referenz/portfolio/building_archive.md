---
description: "atrion API building_archive (POST /buildings/{id}/archive): Archiviert ein Gebäude."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_archive

`POST /api/atrion/v1/buildings/{id}/archive`

Archiviert ein Gebäude. Der Datensatz bleibt gespeichert, nichts wird gelöscht, er lässt sich aber nicht wiederherstellen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `building_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `building.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
