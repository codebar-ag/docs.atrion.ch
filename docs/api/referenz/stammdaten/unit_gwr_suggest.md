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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `apply` | boolean |  | Jede eindeutig passende EWID übernehmen. |
