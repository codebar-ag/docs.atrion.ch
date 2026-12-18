---
description: "atrion API ownership_create (POST /ownerships): Creates a ownership."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_create

`POST /api/atrion/v1/ownerships`

Creates a ownership. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ownership_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `ownership.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_start` | date |  | Owner from; default today. |
| `import_date` | date-time |  | Importiert am |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `is_lessor` | boolean |  | Lessor in the leases; at most one owner on every day. |
| `note` | string |  | Hinweis. |
| `owner` | object | ja | Who owns: exactly one of party (an existing one by id or the data of a new person, company or community) and contact, which stands for its own person or company party (found or created). |
| `owner.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `owner.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `owner.contact.city` | string |  | Ort. |
| `owner.contact.first_name` | string |  | Vorname einer Person. |
| `owner.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `owner.contact.house_number` | string |  | Hausnummer. |
| `owner.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `owner.contact.is_company` | boolean |  | True für eine Firma. |
| `owner.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `owner.contact.last_name` | string |  | Nachname einer Person. |
| `owner.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `owner.contact.street` | string |  | Strasse. |
| `owner.contact.zip` | string |  | PLZ. |
| `owner.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `owner.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `owner.party.contact_id` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `owner.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `owner.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `owner.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `owner.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `owner.party.subtype` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `owner.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `property` | Wert: Id oder Code | ja | Property owned: its id. |
| `share` | number | ja | Share as a fraction above 0 up to 1, e.g. 0.5; on every day the shares add up to at most 1. |
