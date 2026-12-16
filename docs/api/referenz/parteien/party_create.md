---
description: "atrion API party_create (POST /parties): Legt eine Partei an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_create

`POST /api/atrion/v1/parties`

Legt eine Partei an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `party.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `allow_duplicate` | boolean |  | Auch anlegen, wenn ein mögliches Duplikat besteht (sonst 409 possible-duplicate mit den Kandidaten). |
| `members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `contact_id` | integer |  | Für die Art Person oder Firma: der bestehende Kontakt. Ohne ihn wird aus name ein neuer Kontakt angelegt. |
| `date_start` | date |  | Für Person oder Firma: Mitglied ab; Standard heute. |
| `name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `type` | Wert: Id oder Code (`individual`, `company`, `community`) | ja | Parteiart: Id oder Code von atrion.master.party.type. |
| `subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `other`) |  | Art der Gemeinschaft: Id oder Code von atrion.master.community.type; nur für die Art Gemeinschaft. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `street` | string |  | Strassenname |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `street2` | string |  | Strasse2 |
| `zip` | string |  | PLZ |
| `city` | string |  | Ort |
| `canton` | Wert: Id oder Code |  | Status |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Nummer des Postfachs. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_date` | date-time |  | Partei importiert am |
