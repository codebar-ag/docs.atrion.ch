---
description: "atrion API lease_take_over_unit (POST /leases/{id}/take_over_unit): Übernimmt Bezeichnung, Nebenräume, Mitbenützung und Notiz des Objekts erneut in einen …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_take_over_unit

`POST /api/atrion/v1/leases/{id}/take_over_unit`

Übernimmt Bezeichnung, Nebenräume, Mitbenützung und Notiz des Objekts erneut in einen aktiven Mietvertrag, z. B. nachdem eine falsche Kellernummer am Objekt korrigiert wurde. Die Aktivierung übernimmt sie einmal.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_take_over_unit` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.take_over_unit` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
