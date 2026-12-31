---
description: "atrion API document_target_delete (POST /document_targets/{id}/delete): Löscht ein verlangtes Dokument endgültig von der Liste; vorhandene Dokumente bleiben."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_delete

`POST /api/atrion/v1/document_targets/{id}/delete`

Löscht ein verlangtes Dokument endgültig von der Liste; vorhandene Dokumente bleiben. Um es nur auszusetzen, archiviere es. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_target_delete` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `document_target.delete` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
