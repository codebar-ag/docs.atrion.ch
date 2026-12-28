---
description: "atrion API inbox_entry_archive (POST /inbox_entries/{id}/archive): Archiviert einen Eintrag des Eingangs."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_archive

`POST /api/atrion/v1/inbox_entries/{id}/archive`

Archiviert einen Eintrag des Eingangs. Der Datensatz bleibt gespeichert und lässt sich wiederherstellen; nichts wird gelöscht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_archive` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
