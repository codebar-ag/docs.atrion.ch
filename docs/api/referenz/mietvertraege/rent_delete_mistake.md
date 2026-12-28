---
description: "atrion API rent_delete_mistake (POST /rents/{id}/delete_mistake): Löscht einen irrtümlich erfassten Mietzins endgültig: Der Mietzins davor gilt weiter; den …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_delete_mistake

`POST /api/atrion/v1/rents/{id}/delete_mistake`

Löscht einen irrtümlich erfassten Mietzins endgültig: Der Mietzins davor gilt weiter; den ersten Mietzins nur, solange er der einzige eines Vertrags im Entwurf ist. Was einmal gestimmt hat, wird stattdessen archiviert oder beendet. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `rent.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
