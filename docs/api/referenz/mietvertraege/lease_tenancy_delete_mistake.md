---
description: "atrion API lease_tenancy_delete_mistake (POST /lease_tenancies/{id}/delete_mistake): Löscht eine irrtümlich erfasste Mietpartei eines Vertrags endgültig: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_tenancy_delete_mistake

`POST /api/atrion/v1/lease_tenancies/{id}/delete_mistake`

Löscht eine irrtümlich erfasste Mietpartei eines Vertrags endgültig: nur den letzten Wechsel, die Mietpartei davor bleibt. Was einmal gestimmt hat, wird stattdessen archiviert oder beendet. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_tenancy_delete_mistake` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `lease_tenancy.delete_mistake` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |
