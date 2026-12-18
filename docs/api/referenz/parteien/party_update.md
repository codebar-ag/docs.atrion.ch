---
description: "atrion API party_update (PATCH /parties/{id}): Ändert Felder der Partei."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_update

`PATCH /api/atrion/v1/parties/{id}`

Ändert Felder der Partei. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.update` Version 1 |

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
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `canton` | Wert: Id oder Code |  | Status |
| `care_of` | string |  | c/o |
| `city` | string |  | Ort |
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `decedent` | Wert: Id oder Code |  | Bei einer Erbengemeinschaft: die verstorbene Person (Kontakt); die Gemeinschaft wird nach ihr benannt. |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `po_box` | string |  | Nummer des Postfachs. |
| `street` | string |  | Strassenname |
| `street2` | string |  | Strasse2 |
| `subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art der Gemeinschaft: Id oder Code von atrion.master.community.type; nur für die Art Gemeinschaft. |
| `zip` | string |  | PLZ |
