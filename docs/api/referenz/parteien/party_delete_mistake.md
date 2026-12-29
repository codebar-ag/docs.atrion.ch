---
description: "atrion API party_delete_mistake (POST /parties/{id}/delete_mistake): Löscht eine irrtümlich erfasste Partei endgültig: nur solange kein Mandat, Mietvertrag, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_delete_mistake

`POST /api/atrion/v1/parties/{id}/delete_mistake`

Löscht eine irrtümlich erfasste Partei endgültig: nur solange kein Mandat, Mietvertrag, keine Kaution und keine Liegenschaft auf sie verweist, samt Mitgliedschaften und der Adresse einer Gemeinschaft. Was einmal gestimmt hat, wird stattdessen archiviert oder beendet. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `party.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
