---
description: "atrion API lease_deposit_release (POST /lease_deposits/{id}/release): Gibt eine Kaution frei."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_release

`POST /api/atrion/v1/lease_deposits/{id}/release`

Gibt eine Kaution frei. Die Anteile von Mietpartei und Vermieterschaft ergeben zusammen genau das Geleistete; nichts wird verbucht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deposit_release` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_deposit.release` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag der Freigabe; Standard heute, nie in der Zukunft. |
| `amount_tenant` | number | ja | Was die Mietpartei zurückerhält, in CHF. |
| `amount_landlord` | number | ja | Was die Vermieterschaft behält, in CHF. |
