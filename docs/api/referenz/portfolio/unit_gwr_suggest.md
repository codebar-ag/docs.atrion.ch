---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Schlägt die EWID der Objekte eines Gebäudes vor, deren Art eine EWID hat und die noch keine …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Schlägt die EWID der Objekte eines Gebäudes vor, deren Art eine EWID hat und die noch keine haben: Die Wohnungen des GWR zur EGID des Gebäudes werden mit jedem Objekt nach Stockwerk, Zimmern, Fläche (±5 %) und Wohnungsnummer verglichen. Ein Paar, das für beide allein das beste ist und mindestens 0.9 erreicht, wird mit apply übernommen (samt den leeren Wohnungsnummern); die übrigen warten auf der Prüfliste der fehlenden Kennungen. Ist das GWR nicht erreichbar, wird nichts geändert.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_gwr_suggest` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit.gwr_suggest` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `apply` | boolean |  | Jede eindeutig passende EWID übernehmen. |
