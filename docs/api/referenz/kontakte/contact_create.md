---
description: "atrion API contact_create (POST /contacts): Legt einen Kontakt an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_create

`POST /api/atrion/v1/contacts`

Legt einen Kontakt an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `allow_duplicate` | boolean |  | Auch anlegen, wenn ein mögliches Duplikat besteht (sonst 409 possible-duplicate mit den Kandidaten). |
| `name` | string |  | Voller Name; bei Personen aus Vor- und Nachname gebildet, wenn weggelassen. |
| `is_company` | boolean |  | True für eine Firma, false für eine Person. |
| `company` | Wert: Id oder Code |  | Unternehmen, bei dem diese Person Ansprechperson ist. |
| `search_key` | string |  | Kurzname, um den Kontakt schnell zu finden. |
| `first_name` | string |  | Vorname |
| `last_name` | string |  | Nachname |
| `name_addition` | string |  | Zusatzzeile im Adressblock. |
| `nickname` | string |  | Name, mit dem die Person angesprochen wird (eCH-0011 callName). |
| `academic_title` | string |  | Zum Beispiel Dr. oder Prof. |
| `industry` | Wert: Id oder Code |  | Branche oder Beruf: Id oder Code von res.partner.industry (Stammdaten). |
| `gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht |
| `date_of_birth` | date |  | Geburtsdatum |
| `date_of_death` | date |  | Todesdatum |
| `nationality` | Wert: Id oder Code |  | Nationalität: Id oder ISO-3166-Code des Landes, z. B. CH. |
| `place_of_origin` | string |  | Bei Schweizer Bürgerinnen und Bürgern; mehrere durch Komma getrennt, der Heimatkanton gehört zum ersten. |
| `canton_of_origin` | Wert: Id oder Code |  | Heimatkanton |
| `marital_status` | Wert: Id oder Code (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | Zivilstand |
| `occupation` | string |  | Stelle |
| `employer` | string |  | Arbeitgeber |
| `residence_permit` | Wert: Id oder Code (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Ausländerausweis |
| `residence_permit_until` | date |  | Ausländerausweis gültig bis |
| `legal_form` | Wert: Id oder Code (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Rechtsform |
| `business_uid` | string |  | Unternehmens-Identifikationsnummer, CHE-123.456.789. Gespeichert in der Kennung CH_EN. |
| `vat_number` | string |  | Sie können „/“ verwenden, um anzugeben, dass der Kunde keine USt-IdNr. hat. |
| `commercial_register` | string |  | Zum Beispiel CH-020.3.012.345-6. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `tags` | Liste von Wert: Id oder Code |  | Schlagwörter |
| `note` | string |  | Notizen |
| `email` | string |  | Haupt-E-Mail-Adresse, in Kleinbuchstaben gespeichert; weitere unter communications. |
| `phone` | string |  | Haupttelefonnummer, als E.164 gespeichert (nach dem Land des Kontakts); weitere unter communications. |
| `website` | string |  | Hauptwebsite; weitere unter communications. |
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
| `address_block_manual` | boolean |  | Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Importquelle |
| `import_internal_key` | string |  | Interne Importkennung |
| `import_reference` | string |  | Alte Nummer |
