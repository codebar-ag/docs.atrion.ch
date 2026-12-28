---
description: "atrion API inbox_entry_file (POST /inbox_entries/{id}/file): Legt ein Dokument des Eingangs bei seinen Datensätzen ab, mit einer Referenz."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_file

`POST /api/atrion/v1/inbox_entries/{id}/file`

Legt ein Dokument des Eingangs bei seinen Datensätzen ab, mit einer Referenz. Abgelehnt, solange etwas fehlt (siehe missing in inbox_entry.read). Danach ist es ein Dokument (document.read) seines Mandats.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_file` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.file` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
