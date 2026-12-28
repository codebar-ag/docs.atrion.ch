---
description: "atrion API inbox_entry_take_back (POST /inbox_entries/{id}/take_back): Nimmt ein abgelegtes Dokument in den Eingang zurück, zum Beispiel wenn es beim …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_take_back

`POST /api/atrion/v1/inbox_entries/{id}/take_back`

Nimmt ein abgelegtes Dokument in den Eingang zurück, zum Beispiel wenn es beim falschen Mandat abgelegt wurde: Kein Datensatz zeigt es mehr, seine Referenz bleibt. Eine neue Fassung wird nicht zurückgenommen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_take_back` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.take_back` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
