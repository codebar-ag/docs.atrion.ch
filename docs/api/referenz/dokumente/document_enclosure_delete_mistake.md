---
description: "atrion API document_enclosure_delete_mistake (POST /document_enclosures/{id}/delete_mistake): Löscht eine irrtümlich erfasste Beilage endgültig: nur solange …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_delete_mistake

`POST /api/atrion/v1/document_enclosures/{id}/delete_mistake`

Löscht eine irrtümlich erfasste Beilage endgültig: nur solange keine Vorlage sie hat. Was einmal gestimmt hat, wird stattdessen archiviert oder beendet. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_enclosure_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `document_enclosure.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
