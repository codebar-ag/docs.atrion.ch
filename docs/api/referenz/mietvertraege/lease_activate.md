---
description: "atrion API lease_activate (POST /leases/{id}/activate): Aktiviert einen Mietvertrag im Entwurf zusammen mit den verknüpften Verträgen im Entwurf, alle oder …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_activate

`POST /api/atrion/v1/leases/{id}/activate`

Aktiviert einen Mietvertrag im Entwurf zusammen mit den verknüpften Verträgen im Entwurf, alle oder keinen. Nennt alles, was fehlt, auf einmal. Ein Mietvertrag, der bereits geendet hat, wird stattdessen mit lease.terminate erfasst.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_activate` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.activate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
