---
description: "atrion API address_archive (POST /addresses/{id}/archive): Archiviert eine Adresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_archive

`POST /api/atrion/v1/addresses/{id}/archive`

Archiviert eine Adresse. Der Datensatz bleibt gespeichert und lässt sich in atrion wiederherstellen; nichts wird gelöscht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_archive` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
