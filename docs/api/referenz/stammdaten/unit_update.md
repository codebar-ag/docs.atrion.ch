---
description: "atrion API unit_update (PATCH /units/{id}): Ändert Felder des Objekts."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_update

`PATCH /api/atrion/v1/units/{id}`

Ändert Felder des Objekts. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `unit.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `admin_number` | string |  | Administrative Wohnungsnummer (GWR). |
| `ancillary_rooms` | string |  | Nebenräume, z. B. Keller 12. |
| `area_m2` | number |  | Vermietbare Fläche in m². |
| `building` | Wert: Id oder Code |  | Gebäude des Objekts: seine Id. Pflicht ausser bei Objektarten im Freien; hat die Liegenschaft genau ein Gebäude, wird dieses genommen. |
| `ewid` | integer |  | Eidgenössischer Wohnungsidentifikator (GWR), 1 bis 999, eindeutig im Gebäude; nur für Objektarten mit EWID. |
| `floor` | Wert: Id oder Code (`ug3`, `ug2`, `ug1`, `eg`, `og1`, `og2`, `og3`, `og4`, `og5`, `og6`, `og7`, `og8`, `og9`, `og10`, `og11`, `og12`, `og13`, `og14`, `og15`, `og16`, `og17`, `og18`, `og19`, `og20`, `og21`, `og22`, `og23`, `og24`, `og25`, `og26`, `og27`, `og28`, `og29`, `og30`, `dg`, `ag`) |  | Stockwerk: Id oder Code von atrion.master.floor, z. B. og2. |
| `lease_name` | string |  | Name im Mietvertrag; Standard der Name. |
| `name` | string |  | Name; fehlt er, wird er aus Art, Zimmern, Stockwerk und Lage vorgeschlagen. |
| `number` | string |  | Objektnummer, eindeutig in der Liegenschaft, z. B. 101; fehlt sie, die nächste freie Nummer. |
| `oto_id` | string |  | Id der Glasfaserdose (OTO). |
| `physical_number` | string |  | Physische Wohnungsnummer (GWR). |
| `position` | string |  | Lage im Stockwerk, z. B. links. |
| `room_height` | number |  | Raumhöhe in m. |
| `rooms` | number |  | Zimmer in Schritten von 0.5, z. B. 3.5. |
| `shared_use` | string |  | Mitbenutzung, z. B. Garten. |
| `type` | Wert: Id oder Code (`apartment`, `house`, `studio`, `office`, `retail`, `commercial`, `storage`, `hobby`, `ancillary`, `garage_space`, `garage`, `outdoor_parking`, `motorbike`, `other`) |  | Objektart: Id oder Code von atrion.master.unit.type. |
| `usage` | Wert: Id oder Code (`residential`, `commercial`, `mixed`) |  | Nutzung: Id oder Code von atrion.master.unit.usage; Standard aus der Objektart. |
| `value_quota` | number |  | Wertquote in Promille (Stockwerkeigentum). |
