---
description: "atrion API lease_withdraw_termination (POST /leases/{id}/withdraw_termination): Zieht die Kündigung eines noch laufenden Mietvertrags zurück: Vertrag, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_withdraw_termination

`POST /api/atrion/v1/leases/{id}/withdraw_termination`

Zieht die Kündigung eines noch laufenden Mietvertrags zurück: Vertrag, Mietpartei und Belegung des Objekts laufen weiter wie zuvor. Abgelehnt, sobald das Objekt wieder vermietet ist. Die zurückgezogene Kündigung bleibt im Verlauf.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_withdraw_termination` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.withdraw_termination` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `linked_leases` | Liste von uuid |  | Verknüpfte Verträge, deren Kündigung ebenfalls zurückgezogen wird. |
| `reason` | string | ja | Warum die Kündigung zurückgezogen wird. |
