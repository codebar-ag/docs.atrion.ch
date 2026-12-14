---
description: "atrion API party_move (POST /parties/{id}/move): Zügelt eine Partei ab einem Datum an eine neue Adresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_move

`POST /api/atrion/v1/parties/{id}/move`

Zügelt eine Partei ab einem Datum an eine neue Adresse. Die alte Adresse bleibt als beendete Adresse; so bleibt der Verlauf erhalten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_move` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.move` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag des Umzugs; Standard heute. Die alte Hauptadresse endet am Vortag. |
| `street` | string | ja | Strasse. |
| `house_number` | string |  | Hausnummer. |
| `house_number_suffix` | string |  | Zusatz, zum Beispiel a. |
| `street2` | string |  | Zweite Adresszeile. |
| `zip` | string | ja | PLZ. |
| `city` | string | ja | Ort. |
| `canton` | integer |  | Id des Kantons (res.country.state). |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `care_of` | string |  | c/o. |
| `po_box` | string |  | Postfach. |
