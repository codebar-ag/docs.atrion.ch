---
description: "atrion API lease_deadlines (POST /op/lease.deadlines): Listet die Fristen der aktiven Mietverträge auf: den Tag, auf den gekündigt wurde, das Ende einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deadlines

`POST /api/atrion/v1/op/lease.deadlines`

Listet die Fristen der aktiven Mietverträge auf: den Tag, auf den gekündigt wurde, das Ende einer Befristung und einer Mindestdauer, die nächste zuerst.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deadlines` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease.deadlines` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `cursor` | string |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `date_from` | date |  | Fristen ab diesem Tag; Standard heute. |
| `date_to` | date |  | Fristen bis zu diesem Tag. |
| `kinds` | Liste von string: `terminated`, `fixed_end`, `min_end_tenant`, `min_end_landlord` |  | Nur diese Arten. |
| `limit` | integer |  | Einträge je Seite, höchstens 200. |
| `mandate` | uuid |  | Nur Mietverträge dieses Mandats. |
| `property` | uuid |  | Nur Mietverträge dieser Liegenschaft. |
