---
description: "atrion API contact_update (PATCH /contacts/{id}): Ändert Felder des Kontakts."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_update

`PATCH /api/atrion/v1/contacts/{id}`

Ändert Felder des Kontakts. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.update` Version 1 |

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
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `name` | string |  | Voller Name; bei Personen aus Vor- und Nachname gebildet, wenn weggelassen. |
| `company` | Wert: Id oder Code |  | Unternehmen, bei dem diese Person Ansprechperson ist. |
| `search_key` | string |  | Kurzname, um den Kontakt schnell zu finden. |
| `first_name` | string |  | Vorname |
| `last_name` | string |  | Nachname |
| `name_addition` | string |  | Zusatzzeile im Adressblock. |
| `nickname` | string |  | Rufname |
| `academic_title` | string |  | Zum Beispiel Dr. oder Prof. |
| `industry` | Wert: Id oder Code |  | Branche oder Beruf: Id oder Code von atrion.master.industry (Stammdaten). |
| `gender` | Wert: Id oder Code (`female`, `male`, `other`) |  | Geschlecht |
| `date_of_birth` | date |  | Geburtsdatum |
| `date_of_death` | date |  | Todesdatum |
| `nationality` | Wert: Id oder Code |  | Nationalität: Id oder ISO-3166-Code des Landes, z. B. CH. |
| `place_of_origin` | string |  | Heimatort |
| `canton_of_origin` | Wert: Id oder Code |  | Heimatkanton |
| `marital_status` | Wert: Id oder Code (`single`, `married`, `registered_partnership`, `divorced`, `widowed`) |  | Zivilstand |
| `occupation` | string |  | Stelle |
| `employer` | string |  | Arbeitgeber |
| `residence_permit` | Wert: Id oder Code (`l`, `b`, `c`, `ci`, `g`) |  | Ausländerausweis |
| `residence_permit_until` | date |  | Ausländerausweis gültig bis |
| `legal_form` | Wert: Id oder Code (`ag`, `gmbh`, `cooperative`, `association`, `foundation`, `sole_proprietorship`, `partnership`, `public_body`, `other`) |  | Rechtsform |
| `business_uid` | string |  | Unternehmens-Identifikationsnummer, CHE-123.456.789. |
| `vat_number` | string |  | Sie können „/“ verwenden, um anzugeben, dass der Kunde keine USt-IdNr. hat. |
| `commercial_register` | string |  | Handelsregisternummer |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `tags` | Liste von Wert: Id oder Code |  | Schlagwörter |
| `note` | string |  | Notizen |
| `street` | string |  | Strassenname |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `street2` | string |  | Strasse2 |
| `zip` | string |  | PLZ |
| `city` | string |  | Ort |
| `canton` | Wert: Id oder Code |  | Status |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Postfach |
| `address_block_manual` | boolean |  | Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
