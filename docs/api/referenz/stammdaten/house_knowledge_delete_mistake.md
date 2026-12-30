---
description: "atrion API house_knowledge_delete_mistake (POST /house_knowledge/{id}/delete_mistake): Löscht einen irrtümlich erfassten Text des Hauswissens endgültig: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_delete_mistake

`POST /api/atrion/v1/house_knowledge/{id}/delete_mistake`

Löscht einen irrtümlich erfassten Text des Hauswissens endgültig: Nichts verweist auf ihn; frühere Antworten behalten ihr kurzes Zitat. Was einmal gestimmt hat, wird stattdessen archiviert oder beendet. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `house_knowledge_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `house_knowledge.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
