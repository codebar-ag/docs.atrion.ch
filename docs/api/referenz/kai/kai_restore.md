---
description: "atrion API kai_restore (POST /op/kai.restore): Holt ein Gespräch mit Kai aus dem Archiv zurück."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_restore

`POST /api/atrion/v1/op/kai.restore`

Holt ein Gespräch mit Kai aus dem Archiv zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_restore` |
| Recht | atrion_kai.group_kai |
| Art | schreibend |
| Operation | `kai.restore` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ja | Id des Gesprächs. |
