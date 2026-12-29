---
description: "atrion API inbox_entry_retry (POST /inbox_entries/{id}/retry): Liest und erkennt ein Dokument des Eingangs im Hintergrund noch einmal, gründlicher als beim …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_retry

`POST /api/atrion/v1/inbox_entries/{id}/retry`

Liest und erkennt ein Dokument des Eingangs im Hintergrund noch einmal, gründlicher als beim ersten Mal: nach einem Fehler oder wenn Text oder Daten falsch sind. Bereits erfasste Angaben bleiben. Abgelehnt, solange es gelesen wird, mehr als fünfmal am Tag für dasselbe Dokument und sobald die Daten einer anonymisierten Person daraus gelöscht wurden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_retry` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.retry` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
