---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Sucht ein Gebäude im eidgenössischen Gebäude- und Wohnungsregister (GWR): nach seiner …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Sucht ein Gebäude im eidgenössischen Gebäude- und Wohnungsregister (GWR): nach seiner EGID, wenn gesetzt, sonst nach Strasse, Nummer und Postleitzahl. Mit apply liefert ein gefundenes Gebäude (oder die gewählte egid) EGID, Baujahr und Geschosse; sonst wartet das Ergebnis auf der Prüfliste der fehlenden Kennungen. Ist das GWR nicht erreichbar, wird nichts geändert.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `building_gwr_lookup` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `building.gwr_lookup` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `apply` | boolean |  | EGID, Baujahr und Geschosse übernehmen, wenn genau ein Gebäude gefunden oder egid angegeben ist. |
| `egid` | integer |  | Diese EGID statt der eigenen EGID oder Adresse des Gebäudes suchen, z. B. eine von mehreren gefundenen. |
