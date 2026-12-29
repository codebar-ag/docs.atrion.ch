---
description: "atrion API lease_archive (POST /leases/{id}/archive): Archiviert einen Mietvertrag."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_archive

`POST /api/atrion/v1/leases/{id}/archive`

Archiviert einen Mietvertrag. Der Datensatz bleibt gespeichert, nichts wird gelöscht, er lässt sich aber nicht wiederherstellen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `lease.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
