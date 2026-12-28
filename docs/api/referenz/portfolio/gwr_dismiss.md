---
description: "atrion API gwr_dismiss (POST /op/gwr.dismiss): Verwirft einen GWR-Vorschlag der Prüfliste, der nicht passt; das Gebäude oder Objekt bleibt ohne Vorschlag …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_dismiss

`POST /api/atrion/v1/op/gwr.dismiss`

Verwirft einen GWR-Vorschlag der Prüfliste, der nicht passt; das Gebäude oder Objekt bleibt ohne Vorschlag auf der Liste, bis es wieder gesucht wird.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_dismiss` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `gwr.dismiss` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `proposal` | uuid | ja | Id des Vorschlags, aus gwr.missing. |
