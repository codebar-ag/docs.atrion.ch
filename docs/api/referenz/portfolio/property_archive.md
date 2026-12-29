---
description: "atrion API property_archive (POST /properties/{id}/archive): Archiviert eine Liegenschaft."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_archive

`POST /api/atrion/v1/properties/{id}/archive`

Archiviert eine Liegenschaft. Der Datensatz bleibt gespeichert, nichts wird gelöscht, er lässt sich aber nicht wiederherstellen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
