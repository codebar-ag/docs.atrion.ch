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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `academic_title` | string |  | Zum Beispiel Dr. oder Prof. |
| `address_block_manual` | boolean |  | Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
| `allow_duplicate` | boolean |  | Auch anlegen, wenn ein mögliches Duplikat besteht (sonst 409 possible-duplicate mit den Kandidaten). |
| `bank_accounts` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `business_uid` | string |  | Unternehmens-Identifikationsnummer, CHE-123.456.789. Gespeichert in der Kennung CH_EN. |
| `canton` | Wert: Id oder Code |  | Status |
| `canton_of_origin` | Wert: Id oder Code |  | Heimatkanton |
| `care_of` | string |  | c/o |
| `city` | string |  | Ort |
| `commercial_register` | string |  | Zum Beispiel CH-020.3.012.345-6. |
| `communications` | Liste von object |  | Die vollständige Liste: Einträge mit Id werden geändert, ohne Id hinzugefügt, fehlende archiviert. |
| `company` | Wert: Id oder Code |  | Unternehmen, bei dem diese Person Ansprechperson ist. |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `date_of_birth` | date |  | Geburtsdatum |
| `date_of_death` | date |  | Todesdatum |
| `email` | string |  | Haupt-E-Mail-Adresse, in Kleinbuchstaben gespeichert; weitere unter communications. |
| `employer` | string |  | Arbeitgeber |
| `first_name` | string |  | Vorname |
| `gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `import_internal_key` | string |  | Interne Importkennung |
| `import_reference` | string |  | Alte Nummer |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Importquelle |
| `industry` | Wert: Id oder Code |  | Branche oder Beruf: Id oder Code von res.partner.industry (Stammdaten). |
| `is_company` | boolean |  | True für eine Firma, false für eine Person. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Korrespondenzsprache. |
| `last_name` | string |  | Nachname |
| `legal_form` | Wert: Id oder Code (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Rechtsform |
| `marital_status` | Wert: Id oder Code (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | Zivilstand |
| `name` | string |  | Voller Name; bei Personen aus Vor- und Nachname gebildet, wenn weggelassen. |
| `name_addition` | string |  | Zusatzzeile im Adressblock. |
| `nationality` | Wert: Id oder Code |  | Nationalität: Id oder ISO-3166-Code des Landes, z. B. CH. |
| `nickname` | string |  | Name, mit dem die Person angesprochen wird (eCH-0011 callName). |
| `note` | string |  | Notizen |
| `notification_channel` | Wert: Id oder Code (`post`, `email`, `portal`) |  | Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `occupation` | string |  | Stelle |
| `phone` | string |  | Haupttelefonnummer, als E.164 gespeichert (nach dem Land des Kontakts); weitere unter communications. |
| `place_of_origin` | string |  | Bei Schweizer Bürgerinnen und Bürgern; mehrere durch Komma getrennt, der Heimatkanton gehört zum ersten. |
| `po_box` | string |  | Nummer des Postfachs. |
| `po_box_only` | boolean |  | True für ein Postfach ohne Nummer: Im Brief steht nur «Postfach». Mit einer Nummer in po_box zählt diese. |
| `residence_permit` | Wert: Id oder Code (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Ausländerausweis |
| `residence_permit_agreement` | string: `eu_efta`, `other` |  | Unterkategorie nach eCH-0006; leer, wenn nicht bekannt. |
| `residence_permit_until` | date |  | Ausländerausweis gültig bis |
| `search_key` | string |  | Kurzname, um den Kontakt schnell zu finden. |
| `street` | string |  | Strassenname |
| `street2` | string |  | Strasse2 |
| `tags` | Liste von Wert: Id oder Code |  | Schlagwörter |
| `vat_number` | string |  | Sie können „/“ verwenden, um anzugeben, dass der Kunde keine USt-IdNr. hat. |
| `website` | string |  | Hauptwebsite; weitere unter communications. |
| `zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
