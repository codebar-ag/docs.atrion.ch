---
description: "atrion API lease_deposit_reopen (POST /lease_deposits/{id}/reopen): Nimmt die irrtümlich erfasste Freigabe einer Kaution zurück, mit einem Grund."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_reopen

`POST /api/atrion/v1/lease_deposits/{id}/reopen`

Nimmt die irrtümlich erfasste Freigabe einer Kaution zurück, mit einem Grund.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deposit_reopen` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_deposit.reopen` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `reason` | string | ja | Warum die Freigabe zurückgenommen wird. |
