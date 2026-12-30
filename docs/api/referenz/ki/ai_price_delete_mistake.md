---
description: "atrion API ai_price_delete_mistake (POST /ai_prices/{id}/delete_mistake): Löscht einen irrtümlich erfassten Preis endgültig: nur solange kein Aufruf mit ihm …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_delete_mistake

`POST /api/atrion/v1/ai_prices/{id}/delete_mistake`

Löscht einen irrtümlich erfassten Preis endgültig: nur solange kein Aufruf mit ihm berechnet wurde. Ein verwendeter wird in seinem Formular archiviert. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_price_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_price.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
