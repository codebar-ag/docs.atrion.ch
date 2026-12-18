---
description: "atrion API gwr_missing (POST /op/gwr.missing): Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_missing

`POST /api/atrion/v1/op/gwr.missing`

Die Prüfliste der fehlenden GWR-Kennungen: Gebäude ohne EGID und Objekte ohne EWID (wo ihre Art eine hat) von Liegenschaften im Entwurf oder aktiv, je mit ihrem offenen Vorschlag aus building.gwr_lookup oder unit.gwr_suggest. Einen Vorschlag mit gwr.take übernehmen, mit gwr.dismiss verwerfen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `gwr_missing` |
| Recht | atrion User |
| Art | lesend |
| Operation | `gwr.missing` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `kind` | string: `egid`, `ewid` |  | Nur Gebäude (egid) oder nur Objekte (ewid). |
| `limit` | integer |  | Höchstens so viele Einträge. |
| `mandate` | uuid |  | Nur dieses Mandat: seine Id. |
| `offset` | integer |  | So viele Einträge überspringen. |
