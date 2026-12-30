---
description: "atrion API target_rent_create_from_leases (POST /op/target_rent.create_from_leases): Übernimmt die Mietzinse der heutigen Mietverträge ab heute als …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create_from_leases

`POST /api/atrion/v1/op/target_rent.create_from_leases`

Übernimmt die Mietzinse der heutigen Mietverträge ab heute als Soll-Mietzinse, für bis zu 500 Objekte auf einmal, alle oder keines. Ein Objekt mit einem Soll-Mietzins für heute oder später behält ihn, und kein Mietvertrag ändert sich. Ein persönlicher Rabatt wird nicht übernommen. Sieh dir zuerst target_rent.preview_from_leases an.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `target_rent_create_from_leases` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `target_rent.create_from_leases` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `mandate` | uuid |  | Nur die Objekte dieses Mandats. |
| `property` | uuid |  | Nur die Objekte dieser Liegenschaft. |
| `units` | Liste von uuid |  | Nur diese Objekte; ohne units, property und mandate alle, die du sehen darfst. |
