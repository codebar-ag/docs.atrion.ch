---
description: "Das Datenmodell von atrion: Mandate, Portfolio, Mietverträge, Parteien, Stammdaten und Schnittstelle mit allen Feldern, erzeugt aus dem Code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Datenmodell

Die Modelle, die atrion zu Odoo hinzufügt, mit allen eigenen Feldern. Felder von Odoo selbst stehen nicht hier. Wie atrion auf Odoo aufbaut, steht unter [atrion und Odoo](aufbau.md).

## Überblick

Die wichtigsten Verweise (`many2one`). Mandat ist `atrion.mandate`, Partei `atrion.party`, Mitgliedschaft `atrion.party.membership`, Kontakt `res.partner`, Firma `res.company`, Verwaltung `atrion.management.unit`. Rechtsträger eines Mandats ist immer eine Partei.

```mermaid
erDiagram
    Mandat }o--|| Firma : "eigene Firma"
    Mandat }o--|| Verwaltung : "Verwaltung"
    Mandat }o--o| Partei : "Rechtsträger"
    Partei }o--|| Kontakt : "Adresse"
    Mitgliedschaft }o--|| Partei : "Partei"
    Mitgliedschaft }o--|| Kontakt : "Mitglied"
    Kommunikation }o--|| Kontakt : "Kontakt"
    Verwaltung }o--|| Firma : "Verwaltungsfirma"
    Mandat }o--o| Team : "Team"
    Liegenschaft }o--|| Mandat : "Mandat"
    Gebaeude }o--|| Liegenschaft : "Liegenschaft"
    Objekt }o--|| Liegenschaft : "Liegenschaft"
    Objekt }o--o| Gebaeude : "Gebäude"
    Mietvertrag }o--|| Objekt : "Objekt"
    Mietvertrag }o--o| Mietvertrag : "Hauptvertrag"
    Mietpartei }o--|| Mietvertrag : "Mietvertrag"
    Mietpartei }o--|| Partei : "Partei"
    Mietzins }o--|| Mietvertrag : "Mietvertrag"
    Kaution }o--|| Mietvertrag : "Mietvertrag"
    Kuendigung }o--|| Mietvertrag : "Mietvertrag"
    Datenschutzbegehren }o--|| Kontakt : "Person"
```

**Importschlüssel.** Jedes fachliche Modell erbt `atrion.import.mixin` mit `import_source`, `import_internal_key` und `import_reference`. Bei `res.partner` und `res.partner.bank` heissen sie `atrion_import_…`. Die Tabellen unten lassen sie weg.

## Mandate

Ein Mandat ist eine verwaltete Liegenschaft. Jedes Mandat hat seine eigene Odoo-Firma (`res.company`) für die Buchhaltung.

### atrion.mandate

atrion: Mandat. Modul `atrion_api, atrion_base, atrion_contracts, atrion_documents, atrion_mandates, atrion_properties`, erbt `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Ordner der Dokumente |
| `atrion_map_sight` | selection |  | Recht *(berechnet)* |
| `atrion_map_user_id` | → `res.users` |  | Benutzer *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `building_count` | integer |  | Anzahl Gebäude *(berechnet)* |
| `company_id` | → `res.company` | ja | Firma |
| `contract_rent` | monetary |  | Vertragsmietzins pro Monat: Bruttomiete pro Monat der heute laufenden Mietverträge. *(berechnet)* |
| `contract_rent_currency_id` | → `res.currency` |  | Währung des Vertragsmietzinses *(berechnet)* |
| `date_end` | date |  | Ende der Verwaltung |
| `date_start` | date | ja | Beginn der Verwaltung |
| `lang` | selection | ja | Sprache |
| `lease_count` | integer |  | Anzahl Mietverträge *(berechnet)* |
| `legal_owner_contact_pick_id` | → `res.partner` |  | Oder Kontakt wählen: Eine Person oder Firma: atrion verwendet ihre Partei oder legt sie beim Speichern an. *(berechnet)* |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Mitglieder der Partei *(berechnet)* |
| `legal_owner_partner_id` | → `res.partner` |  | Anschrift Rechtsträger: Der Adresskontakt der Partei; er ist die Adresse der Firma. |
| `legal_owner_party_id` | → `atrion.party` |  | Rechtsträger: Immer eine Partei: eine Person, eine Firma oder eine Gemeinschaft. Ein als Rechtsträger gewählter Kontakt erhält seine eigene Partei. |
| `management_company_id` | → `res.company` | ja | Verwaltet durch |
| `management_scope_id` | → `atrion.master.management.scope` | ja | Verwaltungsart |
| `management_unit_id` | → `atrion.management.unit` | ja | Verwaltung |
| `mandate_type_id` | → `atrion.master.mandate.type` | ja | Mandatsart |
| `number` | char | ja | Nummer |
| `opened_at` | datetime |  | Eröffnet am |
| `opened_by_id` | → `res.users` |  | Eröffnet von |
| `opened_channel` | selection |  | Eröffnet über |
| `property_count` | integer |  | Anzahl Liegenschaften *(berechnet)* |
| `property_ids` | ⇇ `atrion.property` |  | Eigenschaften |
| `retention_years` | integer | ja | Aufbewahrung (Jahre): Mindestens 10 Jahre (OR Art. 958f). |
| `state` | selection | ja | Status |
| `team_id` | → `atrion.team` |  | Team: Das Team, das dieses Mandat betreut. |
| `termination_date` | date |  | Gekündigt am |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Kündigungsgrund |
| `unit_count` | integer |  | Anzahl Objekte *(berechnet)* |
| `vacancy_count` | integer |  | Leere Objekte: Heute leere Objekte mit einem Grund, der in die Leerstandsquote zählt. *(berechnet)* |
| `vat_liable` | boolean |  | MWST-pflichtig: Die Buchhaltung des Mandats ist im MWST-Register eingetragen, mit der MWST-Nummer der Mandatsfirma. |
| `vat_liable_start` | date |  | MWST-pflichtig ab |
| `vat_option` | boolean |  | MWST-Option: Vorgabe für neue Liegenschaften des Mandats: für die MWST optiert ab Beginn ihrer Verwaltung. Die Option selbst wird je Liegenschaft geführt (#129). |


## Parteien und Mitgliedschaften

Eine Partei ist eine Person, eine Firma oder eine Gemeinschaft (etwa eine Erbengemeinschaft). Ihre Mitglieder sind Kontakte mit Rolle, Anteil und Zeitraum.

### atrion.party

atrion: Partei. Modul `atrion_contracts, atrion_documents, atrion_mandates, atrion_parties, atrion_properties`, erbt `atrion.archive.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `community_default_role_id` | → `atrion.master.membership.role` |  | Vorgegebene Rolle der Mitglieder: Rolle, die ein neues Mitglied erhält, wenn keine andere angegeben ist. *(berechnet)* |
| `community_name_rule` | selection |  | Namensregel: Wie atrion den Namen einer Gemeinschaft dieser Art aus ihren aktuellen Mitgliedern bildet. *(berechnet)* |
| `community_type_id` | → `atrion.master.community.type` |  | Art der Gemeinschaft |
| `contact_count` | integer |  | Anzahl Kontakte: Der Anschriftskontakt und die heutigen Mitglieder. *(berechnet)* |
| `decedent_id` | → `res.partner` |  | Verstorbene Person: Für eine Erbengemeinschaft: die verstorbene Person, deren Nachlass sie verwaltet. Die Gemeinschaft wird nach ihr benannt. |
| `has_shares` | boolean |  | Mitglieder haben Anteile: Anteile hat nur eine Gemeinschaft, deren Art Anteile kennt; Person, Firma und Arten ohne Anteile zeigen keine Spalte Anteil. *(berechnet)* |
| `lease_count` | integer |  | Anzahl Mietverträge *(berechnet)* |
| `mandate_count` | integer |  | Anzahl Mandate: Mandate, deren rechtliche Eigentümerschaft die Partei ist. *(berechnet)* |
| `member_ids` | ⇄ `res.partner` |  | Aktuelle Mitglieder *(berechnet)* |
| `members_source` | char |  | Mitglieder ergeben sich aus: Woher die Mitglieder kommen, wenn sie nicht von Hand geführt werden. *(berechnet)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Mitgliedschaften |
| `number` | char |  | Nummer: Wird beim Erfassen aus der Nummernfolge atrion.party.number vergeben. |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Eigentum |
| `partner_id` | → `res.partner` | ja | Adresse: Briefe und Rechnungen gehen an diesen Kontakt. Bei einer Person oder Firma ist es der Kontakt selbst. |
| `party_letter_salutation` | char |  | Briefanrede der Partei *(berechnet)* |
| `party_salutation` | char |  | Anrede der Partei *(berechnet)* |
| `party_type_code` | char |  | Artcode: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `party_type_id` | → `atrion.master.party.type` | ja | Art |
| `property_count` | integer |  | Anzahl Liegenschaften: Liegenschaften, die der Partei heute gehören. *(berechnet)* |
| `share_bar` | html |  | Anteile der Mitglieder *(berechnet)* |
| `unit_ownership_ids` | ⇇ `atrion.unit.ownership` |  | Besessene Objekte |


### atrion.party.membership

atrion: Mitgliedschaft. Modul `atrion_parties`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `contact_id` | → `res.partner` | ja | Mitglied |
| `correction_note` | text |  | Korrekturvermerk |
| `date_end` | date |  | Mitglied bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Mitglied ab |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Grund des Endes |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `party_has_shares` | boolean |  | Partei hat Anteile: Anteile hat nur eine Gemeinschaft, deren Art Anteile kennt; Person, Firma und Arten ohne Anteile zeigen keine Spalte Anteil. *(berechnet)* |
| `party_id` | → `atrion.party` | ja | Partei |
| `role_id` | → `atrion.master.membership.role` | ja | Rolle |
| `role_label` | char |  | Rolle des Mitglieds: Die Rolle nach dem Geschlecht des Mitglieds: Eigentümerin, Eigentümer, sonst neutral. *(berechnet)* |
| `share` | float |  | Anteil: Bruchteil zwischen 0 und 1, zum Beispiel eine Miteigentumsquote. |


## Kontakte

Kontakte sind Odoos `res.partner`. atrion fügt Felder mit dem Präfix `atrion_` hinzu und führt Kommunikationswege in einem eigenen Modell.

### res.partner

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_anonymised_on` | datetime |  | Anonymisiert am: Die Personendaten dieses Kontakts wurden endgültig gelöscht. |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Weitere Kommunikation: Telefonnummern, E-Mail-Adressen und Websites neben den Hauptwerten des Kontakts. |
| `atrion_contact_person_ids` | ⇇ `res.partner` |  | Ansprechpersonen: Personen, die für diese Firma arbeiten (#248). |
| `atrion_dispute_note` | text |  | Bestreitungsvermerk: Die Person bestreitet Daten, die nicht überprüft werden können oder aufbewahrt werden müssen; der Vermerk begleitet die Daten überall, wo sie gezeigt werden (Art. 32 Abs. 3 DSG). |
| `atrion_has_mandate` | boolean |  | Gehört zu einem Mandat: Rechtsträger eines Mandats, Eigentümer einer seiner Liegenschaften oder eines seiner Objekte oder Mitglied einer solchen Partei. *(berechnet)* |
| `atrion_is_party_address` | boolean |  | Anschrift einer Gemeinschaft: Die Anschrift einer Gemeinschaft; sie ist nie selbst Mitglied. |
| `atrion_lease_count` | integer |  | Mietverträge des Kontakts: Mietverträge der Parteien, zu denen der Kontakt gehört oder gehörte. *(berechnet)* |
| `atrion_managed` | boolean |  | atrion-Kontakt: Von atrion gesetzt, sobald atrion den Kontakt verwendet. atrion-Ansichten, REST und MCP zeigen nur diese. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Mitgliedschaften in Parteien |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Zusammengeführte Kontakte: In diesen Kontakt zusammengeführte Dubletten, mit ihren Importkennungen. |
| `atrion_name_key` | char |  | Name für die Dublettensuche |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Zustellweg: Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `atrion_party_count` | integer |  | Anzahl Parteien: Parteien, in denen der Kontakt heute Mitglied ist oder deren Anschrift er ist. *(berechnet)* |
| `atrion_party_id` | → `atrion.party` |  | Partei dieser Anschrift *(berechnet)* |
| `atrion_property_count` | integer |  | Anzahl Liegenschaften ihrer Parteien: Liegenschaften, die seinen Parteien heute gehören. *(berechnet)* |
| `atrion_relation_badge` | char |  | Abzeichen der Beziehung: Z. B. «verbeiständet», solange eine Beistandschaft läuft. *(berechnet)* |
| `atrion_relation_ids` | ⇄ `atrion.contact.relation` |  | Beziehungen: Beziehungen des Kontakts in beide Richtungen, laufende und beendete. *(berechnet)* |
| `atrion_search_key` | char |  | Suchbegriff: Kurzname, um den Kontakt schnell zu finden. |
| `atrion_self_id` | → `res.partner` |  | Name: Der Kontakt selbst, damit eine Liste seinen Namen als Link zeigt. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_type` | selection |  | Kontaktart: Wechsel zwischen Person und Unternehmen; entspricht «Ist ein Unternehmen». *(berechnet)* |
| `industry_id` | → `res.partner.industry` |  | Branche/Beruf: Branche einer Firma oder Beruf einer Person; gepflegt in den Stammdaten. |
| `is_company` | boolean |  | Ist ein Unternehmen: Markieren, falls der Kontakt ein Unternehmen ist, andernfalls ist es eine Person |
| `l10n_ch_academic_title` | char |  | Titel: Zum Beispiel Dr. oder Prof. |
| `l10n_ch_address_block` | text |  | Adressblock: Empfängerblock nach den Regeln der Schweizerischen Post. |
| `l10n_ch_address_block_manual` | boolean |  | Adressblock von Hand: Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
| `l10n_ch_address_block_warning` | char |  | Warnung zum Adressblock *(berechnet)* |
| `l10n_ch_address_type_id` | → `l10n_ch.address.type` |  | Adressart: Wird in Odoos eigenem Feld Art gespeichert, das Odoo für Rechnungs- und Lieferadressen verwendet. *(berechnet)* |
| `l10n_ch_bfs_number` | integer |  | BFS-Nummer *(berechnet)* |
| `l10n_ch_call_name` | char |  | Rufname: Name, mit dem die Person angesprochen wird (eCH-0011 callName). |
| `l10n_ch_canton_of_origin_id` | → `res.country.state` |  | Heimatkanton |
| `l10n_ch_care_of` | char |  | c/o |
| `l10n_ch_commercial_register` | char |  | Handelsregisternummer: Zum Beispiel CH-020.3.012.345-6. |
| `l10n_ch_date_end` | date |  | Gültig bis |
| `l10n_ch_date_of_birth` | date |  | Geburtsdatum |
| `l10n_ch_date_of_death` | date |  | Todesdatum |
| `l10n_ch_date_start` | date |  | Gültig ab |
| `l10n_ch_employer` | char |  | Arbeitgeber |
| `l10n_ch_first_name` | char |  | Vorname |
| `l10n_ch_gender_id` | → `l10n_ch.gender` |  | Geschlecht |
| `l10n_ch_house_number_suffix` | char |  | Hausnummerzusatz: Zum Beispiel a in 12a. |
| `l10n_ch_is_swiss` | boolean |  | Schweizer Bürger/in *(berechnet)* |
| `l10n_ch_last_name` | char |  | Nachname |
| `l10n_ch_legal_form_id` | → `l10n_ch.legal.form` |  | Rechtsform |
| `l10n_ch_legal_form_registered` | boolean |  | Im Handelsregister: Rechtsformen der Gruppe 01, im Handelsregister eingetragen. *(berechnet)* |
| `l10n_ch_letter_salutation` | char |  | Briefanrede *(berechnet)* |
| `l10n_ch_marital_status_id` | → `l10n_ch.marital.status` |  | Zivilstand |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Gemeinde: Gemeinde der Adresse, aus dem amtlichen Ortschaftenverzeichnis. |
| `l10n_ch_name_addition` | char |  | Namenszusatz: Zusatzzeile im Adressblock. |
| `l10n_ch_nationality_id` | → `res.country` |  | Nationalität |
| `l10n_ch_place_of_origin` | char |  | Heimatort: Bei Schweizer Bürgerinnen und Bürgern; mehrere durch Komma getrennt, der Heimatkanton gehört zum ersten. |
| `l10n_ch_po_box` | char |  | Postfach: Nummer des Postfachs. |
| `l10n_ch_po_box_only` | boolean |  | Postfach ohne Nummer |
| `l10n_ch_reported_date` | date |  | Gemeldet am: Wann die Adressänderung gemeldet wurde. |
| `l10n_ch_residence_permit_agreement` | selection |  | Ausweis nach Abkommen: Unterkategorie nach eCH-0006; leer, wenn nicht bekannt. |
| `l10n_ch_residence_permit_expired` | boolean |  | Ausländerausweis abgelaufen *(berechnet)* |
| `l10n_ch_residence_permit_id` | → `l10n_ch.residence.permit` |  | Ausländerausweis |
| `l10n_ch_residence_permit_until` | date |  | Ausländerausweis gültig bis |
| `l10n_ch_salutation` | char |  | Anrede *(berechnet)* |
| `l10n_ch_uid` | char |  | UID: Unternehmens-Identifikationsnummer, CHE-123.456.789. Gespeichert in der Kennung CH_EN. |
| `l10n_ch_zefix_pending` | boolean |  | Wartet auf ZEFIX |
| `l10n_ch_zefix_status` | selection |  | Status im Handelsregister |
| `l10n_ch_zefix_updated_at` | datetime |  | Aus ZEFIX aktualisiert |
| `type` | selection |  | Adresstyp |


### atrion.communication

atrion: Kommunikation. Modul `atrion_parties, atrion_privacy`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `communication_type_code` | char |  | Artcode: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `communication_type_id` | → `atrion.master.communication.type` | ja | Art |
| `note` | char |  | Bemerkung: Zum Beispiel: nur abends. |
| `partner_id` | → `res.partner` | ja | Kontakt |
| `sequence` | integer |  | Reihenfolge |
| `value` | char | ja | Wert |


### res.partner.bank

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_date_end` | date |  | Gültig bis |
| `atrion_date_start` | date |  | Gültig ab |
| `atrion_holder_address` | char |  | Adresse Kontoinhaberschaft: Adresse einer abweichenden Kontoinhaberin. |
| `atrion_note` | char |  | Bemerkung |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Verwendung |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `l10n_ch_bank_id` | → `l10n_ch.bank` |  | Bank (Bankenstamm): Die Bank der IID im Bankenstamm von SIX, aus der IBAN gesetzt. |
| `l10n_ch_bank_notice` | selection |  | Bankhinweis |
| `l10n_ch_bank_notice_text` | char |  | Text des Bankhinweises *(berechnet)* |
| `l10n_ch_iid` | integer |  | IID: Stellen 5 bis 9 einer IBAN aus der Schweiz oder Liechtenstein. |


## Organisation

Die Verwaltungsfirma ist die eine `res.company` mit `atrion_is_management_company`. Verwaltungen teilen sie in Einheiten. Teams (App Berechtigungen) betreuen Mandate.

### res.company

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Verwaltungsfirma: Die Verwaltung selbst, im Unterschied zu den Unternehmen ihrer Mandate. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandat: Gesetzt bei der Company eines Mandats. |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |


### atrion.management.unit

atrion: Verwaltung. Modul `atrion_base, atrion_documents, atrion_properties`, erbt `atrion.master.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `letterhead_color` | char | ja | Farbe: Farbe des Namens und der Titel, z. B. #0B1F3A. |
| `letterhead_font` | selection | ja | Schriftart |
| `letterhead_footer` | text |  | Fusszeile: Unten auf jeder Seite; ohne Angabe die Absenderzeile. |
| `letterhead_line_color` | char | ja | Farbe der Linien: Farbe der Linien in Tabellen und über der Fusszeile, z. B. #C3CFDB. |
| `letterhead_logo` | binary |  | Logo: Steht oben auf den Dokumenten anstelle des Namens. |
| `letterhead_logo_base64` | text |  | Logo (Base64): Die Bilddatei (PNG, JPEG oder SVG), Base64-codiert; null entfernt das Logo. *(berechnet)* |
| `letterhead_place` | char |  | Ort: Vor dem Datum; ohne Angabe der Ort der Verwaltung. |
| `letterhead_sender` | text |  | Absender: Die Zeilen oben rechts auf den Dokumenten; ohne Angabe die Adresse der Verwaltung. |
| `letterhead_sender_line` | char |  | Absenderzeile: Eine Zeile über der Empfängeradresse im Adressfenster; ohne Angabe Name und Adresse der Verwaltung. |
| `letterhead_window` | selection | ja | Adressfenster: Seite des Fensters der Couverts; SN 010130 erlaubt beide. |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `management_company_id` | → `res.company` | ja | Verwaltungsfirma |
| `mandate_count` | integer |  | Anzahl Mandate *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `partner_id` | → `res.partner` |  | Adresse: Adresse und Absender der Briefe dieser Verwaltung. |
| `property_count` | integer |  | Anzahl Liegenschaften *(berechnet)* |
| `sequence` | integer |  | Reihenfolge |
| `team_ids` | ⇄ `atrion.team` |  | Teams: Die Teams, die für diese Verwaltung arbeiten. |
| `unit_count` | integer |  | Anzahl Objekte *(berechnet)* |
| `user_ids` | ⇄ `res.users` |  | Benutzer: atrion User, die die Mandate dieser Verwaltung sehen. |


### atrion.team

atrion: Team. Modul `atrion_base`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `clerk_user_id` | → `res.users` |  | Sachbearbeitung |
| `code` | char |  | Code: Fester Kurzschlüssel des Teams, z. B. seine Nummer in Rimo (``verwgebiet``). |
| `email` | char |  | E-Mail |
| `management_unit_ids` | ⇄ `atrion.management.unit` |  | Verwaltungen: Die Verwaltungen, für die das Team arbeitet. |
| `mandate_count` | integer |  | Anzahl Mandate *(berechnet)* |
| `mandate_ids` | ⇇ `atrion.mandate` |  | Mandate |
| `member_ids` | ⇄ `res.users` |  | Mitglieder |
| `name` | char | ja | Name |
| `phone` | char |  | Telefon |
| `responsible_user_id` | → `res.users` |  | Verantwortung |
| `sequence` | integer |  | Reihenfolge |


### res.users

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Verwaltungen: Ein atrion User sieht nur die Mandate dieser Verwaltungen. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: Die Teams, in denen der Benutzer Mitglied ist. |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |


## Portfolio

Eine Liegenschaft gehört zu einem Mandat, hat Gebäude und besteht aus Objekten. Eigentum, Soll-Mietzins und Verteilschlüssel sind Zeitscheiben mit Beginn und Ende.

### atrion.property

atrion: Liegenschaft. Modul `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, erbt `atrion.chosen.mandates.mixin`, `atrion.contract.rent.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `allocation_keys_html` | html |  | Verteilschlüssel *(berechnet)* |
| `analytic_account_id` | → `account.analytic.account` |  | Analytikkonto: Mit der Liegenschaft im Plan «Liegenschaften» der Mandatsfirma angelegt; Code und Name folgen der Liegenschaft. |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_documents_folder_id` | → `documents.document` |  | Ordner der Dokumente |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `building_count` | integer |  | Anzahl Gebäude *(berechnet)* |
| `building_ids` | ⇇ `atrion.building` |  | Gebäude |
| `canton_id` | → `res.country.state` |  | Kanton |
| `city` | char | ja | Ort |
| `city_id` | → `res.city` |  | Ortschaft: Die amtliche Ortschaft der Postleitzahl. |
| `company_id` | → `res.company` |  | Firma |
| `condominium_house_html` | html |  | Hausansicht *(berechnet)* |
| `condominium_html` | html |  | Stockwerkeinheiten *(berechnet)* |
| `contract_rent` | monetary |  | Vertragsmietzins pro Monat: Bruttomiete pro Monat der heute laufenden Mietverträge. *(berechnet)* |
| `contract_rent_currency_id` | → `res.currency` |  | Währung des Vertragsmietzinses *(berechnet)* |
| `country_id` | → `res.country` | ja | Land |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Ende der Verwaltung |
| `date_start` | date | ja | Beginn der Verwaltung |
| `egrid` | char |  | EGRID: Eidgenössischer Grundstücksidentifikator: CH und 12 Ziffern. |
| `end_reason` | text |  | Grund des Endes: Weshalb die Verwaltung der Liegenschaft endet. |
| `is_condominium` | boolean |  | Stockwerkeigentum: Das Mandat ist vom Typ Stockwerkeigentum: Objekte haben eigene Eigentümer. *(berechnet)* |
| `l10n_ch_bfs_number` | integer |  | BFS-Nummer *(berechnet)* |
| `l10n_ch_house_number_suffix` | char |  | Hausnummerzusatz: Zum Beispiel a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Gemeinde: Gemeinde der Adresse, aus dem amtlichen Ortschaftenverzeichnis. |
| `lease_count` | integer |  | Anzahl Mietverträge *(berechnet)* |
| `lease_notice_dates` | char |  | Ortsübliche Kündigungstermine: Tage des Jahres, auf die an diesem Ort gekündigt wird, z. B. 31.3., 30.9.; für neue Verträge vorgeschlagen anstelle der Termine der Vertragsart. |
| `mandate_id` | → `atrion.mandate` | ja | Mandat |
| `mandate_number` | char |  | Mandatsnummer *(berechnet)* |
| `market_value` | monetary |  | Verkehrswert |
| `mortgage_ids` | ⇇ `atrion.property.mortgage` |  | Hypotheken |
| `mortgage_total` | monetary |  | Hypotheken heute: Summe der heute laufenden Hypotheken. *(berechnet)* |
| `name` | char | ja | Name: Aus Strasse und Nummer vorgeschlagen, wenn leer. |
| `note` | html |  | Beschreibung |
| `number` | char | ja | Nummer: Eindeutig in der ganzen Instanz; aus dem Nummernkreis vorgeschlagen, wenn leer. |
| `number_sort` | integer |  | Nummer (zum Sortieren) |
| `owner_count` | integer |  | Eigentümerschaft heute: Anzahl Parteien, denen die Liegenschaft heute gehört. *(berechnet)* |
| `owner_count_label` | char |  | Eigentümerschaft heute (Text) *(berechnet)* |
| `owner_differs` | boolean |  | Eigentümerschaft weicht vom Rechtsträger ab: Die heutige Eigentümerschaft ist nicht nur der Rechtsträger des Mandats. Nur ein Hinweis: erlaubt, z. B. nach dem Verkauf eines Anteils. *(berechnet)* |
| `owner_differs_hint` | html |  | Hinweis Eigentümerschaft *(berechnet)* |
| `owner_share` | float |  | Eigentum heute (%): Summe der Anteile der heutigen Eigentümerschaft, in %. *(berechnet)* |
| `owner_share_label` | char |  | Heute im Eigentum (Text) *(berechnet)* |
| `ownership_bar` | html |  | Anteile heute *(berechnet)* |
| `ownership_form_hint` | char |  | Hinweis Eigentumsform *(berechnet)* |
| `ownership_form_id` | → `atrion.master.ownership.form` |  | Eigentumsform: Wie im Grundbuch. Vorgeschlagen aus den Parteien, denen die Liegenschaft heute gehört: eine Partei Alleineigentum, mehrere Miteigentum, Erbengemeinschaft oder Einfache Gesellschaft Gesamteigentum, Mandatsart Stockwerkeigentum Stockwerkeigentum. Ändere sie, wo das Grundbuch etwas anderes sagt. |
| `ownership_form_manual` | boolean |  | Eigentumsform von Hand gesetzt |
| `ownership_hint` | char |  | Hinweis zum Eigentum *(berechnet)* |
| `ownership_ids` | ⇇ `atrion.property.ownership` |  | Eigentum |
| `ownership_incomplete` | boolean |  | Eigentum unvollständig: Die heutige Eigentümerschaft hält weniger als 100 %. *(berechnet)* |
| `property_type_id` | → `atrion.master.property.type` | ja | Liegenschaftsart |
| `state` | selection | ja | Status |
| `state_id` | → `res.country.state` |  | Status |
| `street_name` | char | ja | Strasse |
| `street_number` | char |  | Hausnummer |
| `target_rent_count` | integer |  | Objekte mit Soll-Mietzins *(berechnet)* |
| `tax_value` | monetary |  | Steuerwert |
| `unit_count` | integer |  | Anzahl Objekte *(berechnet)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Objekte |
| `units_without_owner` | integer |  | Objekte ohne Eigentümer *(berechnet)* |
| `vacancy_count` | integer |  | Leere Objekte: Heute leere Objekte mit einem Grund, der in die Leerstandsquote zählt. *(berechnet)* |
| `value_quota_deviates` | boolean |  | Wertquoten ergeben nicht 1000 ‰: Die Wertquoten der aktiven Objekte ergeben nicht 1000 ‰. *(berechnet)* |
| `value_quota_label` | char |  | Wertquoten *(berechnet)* |
| `value_quota_total` | float |  | Summe der Wertquoten (‰) *(berechnet)* |
| `vat_option` | boolean |  | MWST-Option: Heute für die MWST optiert, aus dem Zeitraum unten. *(berechnet)* |
| `vat_option_art22` | boolean |  | Echt optiert (Art. 22 MWSTG): Die Mieten werden mit einer echten Option nach Art. 22 MWSTG versteuert («echt optiert» in Rimo R5). |
| `vat_option_end` | date |  | MWST optiert bis |
| `vat_option_full` | boolean |  | Ganze Liegenschaft optiert (100 %): Die Option gilt für alle Objekte: Der Vorsteueranteil der Liegenschaft ist 100 % («optiert100» in Rimo R5). |
| `vat_option_start` | date |  | MWST optiert ab |
| `zip` | char | ja | PLZ |


### atrion.building

atrion: Gebäude. Modul `atrion_documents, atrion_properties, atrion_quality`, erbt `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `l10n_ch.address.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `city` | char | ja | Ort |
| `city_id` | → `res.city` |  | Ortschaft: Die amtliche Ortschaft der Postleitzahl. |
| `company_id` | → `res.company` |  | Firma |
| `country_id` | → `res.country` | ja | Land |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `egid` | integer |  | EGID: Eidgenössischer Gebäudeidentifikator (GWR): 1 bis 999 999 999. |
| `floors_above` | integer |  | Geschosse über Terrain |
| `floors_below` | integer |  | Geschosse unter Terrain |
| `group` | char |  | Gruppe: Überbauung oder Block, zu dem das Gebäude gehört, z. B. «Überbauung Seepark». |
| `gwr_checked_at` | datetime |  | Im GWR geprüft |
| `insurance_value` | monetary |  | Versicherungswert |
| `insurance_value_date` | date |  | Versicherungswert per |
| `l10n_ch_bfs_number` | integer |  | BFS-Nummer *(berechnet)* |
| `l10n_ch_house_number_suffix` | char |  | Hausnummerzusatz: Zum Beispiel a in 12a. |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Gemeinde: Gemeinde der Adresse, aus dem amtlichen Ortschaftenverzeichnis. |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(berechnet)* |
| `name` | char | ja | Name: Aus Strasse und Nummer vorgeschlagen, wenn leer. |
| `property_id` | → `atrion.property` | ja | Liegenschaft |
| `property_number` | char |  | Liegenschaftsnummer: Eindeutig in der ganzen Instanz; aus dem Nummernkreis vorgeschlagen, wenn leer. *(berechnet)* |
| `property_state` | selection |  | Status der Liegenschaft *(berechnet)* |
| `state_id` | → `res.country.state` |  | Kanton |
| `street_name` | char | ja | Strasse |
| `street_number` | char |  | Hausnummer |
| `unit_count` | integer |  | Anzahl Objekte *(berechnet)* |
| `unit_ids` | ⇇ `atrion.unit` |  | Objekte |
| `volume_m3` | float |  | Volumen (m³) |
| `year_built` | integer |  | Baujahr |
| `year_renovated` | integer |  | Renovationsjahr |
| `zip` | char | ja | PLZ |


### atrion.unit

atrion: Objekt. Modul `atrion_contracts, atrion_documents, atrion_properties, atrion_quality`, erbt `atrion.archive.mixin`, `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lease.count.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `admin_number` | char |  | Administrative Wohnungsnummer |
| `allocation_keys_html` | html |  | Verteilschlüssel *(berechnet)* |
| `ancillary_room_ids` | ⇇ `atrion.unit.ancillary.room` |  | Nebenräume: Räume, die die Mieterschaft allein benützt, z. B. Kellerabteil K 05. |
| `area_m2` | float |  | Fläche (m²): Vermietbare Fläche. |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `building_id` | → `atrion.building` |  | Gebäude: Pflicht ausser bei Objekten im Freien, z. B. einem Aussenparkplatz. |
| `building_name` | char |  | Gebäudename: Aus Strasse und Nummer vorgeschlagen, wenn leer. *(berechnet)* |
| `company_id` | → `res.company` |  | Firma |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `end_reason` | char |  | Grund des Endes: Warum das Objekt beendet wurde, angegeben beim Archivieren. |
| `equipment_ids` | ⇄ `atrion.master.equipment` |  | Ausstattung: Was das Objekt hat, z. B. Geschirrspüler, Balkon, Parkett. |
| `ewid` | integer |  | EWID: Eidgenössischer Wohnungsidentifikator (GWR) innerhalb der EGID des Gebäudes: 1 bis 999. |
| `external_number_ids` | ⇇ `atrion.unit.external.number` |  | Externe Nummern |
| `first_vacancy_start` | date |  | Beginn des ersten Leerstands: Bleibt erhalten, wenn eine andere Belegung den ersten Leerstand ersetzt, damit er zurückkommt, wenn sich diese verschiebt. |
| `fit_out_standard_id` | → `atrion.master.fit.out.standard` |  | Ausbaustandard: Wie das Objekt ausgebaut ist, z. B. gehoben. |
| `floor_id` | → `atrion.master.floor` |  | Geschoss |
| `full_number` | char |  | Vollständige Nummer: Liegenschafts- und Objektnummer, z. B. 12/101. |
| `is_condominium` | boolean |  | Stockwerkeigentum: Das Mandat ist vom Typ Stockwerkeigentum: Objekte haben eigene Eigentümer. *(berechnet)* |
| `key_override_ids` | ⇇ `atrion.unit.key.override` |  | Übersteuerte Schlüssel |
| `lease_count` | integer |  | Anzahl Mietverträge *(berechnet)* |
| `lease_date_end` | date |  | Vermietet bis *(berechnet)* |
| `lease_date_start` | date |  | Vermietet seit *(berechnet)* |
| `lease_gross` | monetary |  | Bruttomiete des Mietvertrags *(berechnet)* |
| `lease_id` | → `atrion.lease` |  | Mietvertrag heute *(berechnet)* |
| `lease_ids` | ⇇ `atrion.lease` |  | Mietverträge |
| `lease_name` | char |  | Bezeichnung im Mietvertrag: Standard: der Name. |
| `lease_note` | text |  | Notiz für den Mietvertrag |
| `lease_sequence` | integer |  | Letzte Vertragsnummer: Laufnummer des letzten Vertrags des Objekts; eine Nummer wird nie neu vergeben. |
| `lease_tenant_id` | → `atrion.party` |  | Aktuelle Mietpartei *(berechnet)* |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(berechnet)* |
| `name` | char | ja | Name: Vorschlag aus Art, Zimmern, Geschoss und Lage, z. B. «3.5-Zimmer-Wohnung, 2. OG links». |
| `number` | char | ja | Nummer: Eindeutig in der Liegenschaft; leer die nächste freie Nummer. |
| `number_sort` | integer |  | Nummer (zum Sortieren) |
| `occupancy_count` | integer |  | Anzahl Belegungen *(berechnet)* |
| `occupancy_id` | → `atrion.occupancy` |  | Belegung heute *(berechnet)* |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Belegung |
| `occupancy_state` | selection |  | Status: Nur aus der Belegung abgeleitet, nie von Hand gesetzt; jede Nacht nachgeführt. |
| `oto_id` | char |  | OTO-ID: Kennung der Glasfaser-Steckdose: die laufende externe Nummer der Art «Glasfaser (OTO)». |
| `owner_address` | char |  | Adresse des Eigentümers *(berechnet)* |
| `owner_ids` | ⇇ `atrion.unit.ownership` |  | Eigentümer |
| `owner_occupied_label` | char |  | Verwendung: Ob die Eigentümerschaft im Objekt wohnt, sonst der heutige Status des Objekts. *(berechnet)* |
| `owner_since` | date |  | Eigentümer seit *(berechnet)* |
| `owner_today_ids` | ⇄ `atrion.party` |  | Eigentümerschaft heute *(berechnet)* |
| `owner_today_label` | char |  | Eigentümerschaft: Die Parteien, die das Objekt heute besitzen. *(berechnet)* |
| `physical_number` | char |  | Physische Wohnungsnummer |
| `position` | char |  | Lage: Links, Mitte, rechts, ... |
| `predecessor_ids` | ⇄ `atrion.unit` |  | Ersetzt: Objekte, die dieses ersetzt: darin zusammengelegt oder daraus geteilt. |
| `property_id` | → `atrion.property` | ja | Liegenschaft |
| `property_number` | char |  | Liegenschaftsnummer: Eindeutig in der ganzen Instanz; aus dem Nummernkreis vorgeschlagen, wenn leer. *(berechnet)* |
| `property_state` | selection |  | Status der Liegenschaft *(berechnet)* |
| `room_height` | float |  | Raumhöhe (m) |
| `rooms` | float |  | Zimmer |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Mitbenützung: Räume und Flächen, die die Mieterschaft mit anderen teilt, z. B. die Waschküche. |
| `successor_ids` | ⇄ `atrion.unit` |  | Nachfolgeobjekte: Objekte, die dieses ersetzen, wenn es mit einem anderen zusammengelegt oder geteilt wurde. Nach der Regel des Bundesamts für Statistik (BFS) erhält eine zusammengelegte oder geteilte Wohnung im GWR eine neue EWID, die alte wird nicht wieder vergeben; für die administrative Wohnungsnummer gilt dasselbe. |
| `target_charges` | monetary |  | Nebenkosten: Nebenkosten pro Monat, akonto und pauschal. *(berechnet)* |
| `target_gross` | monetary |  | Bruttomiete: Nettomiete und Nebenkosten pro Monat. *(berechnet)* |
| `target_net` | monetary |  | Nettomiete: Nettomiete pro Monat, Rabatte abgezogen. *(berechnet)* |
| `target_net_per_m2_year` | monetary |  | Netto pro m² und Jahr: Nettomiete eines Jahres geteilt durch die Fläche des Objekts; leer ohne Fläche. *(berechnet)* |
| `target_rent_html` | html |  | Mietzins heute *(berechnet)* |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Soll-Mietzins heute *(berechnet)* |
| `target_rent_ids` | ⇇ `atrion.unit.target.rent` |  | Soll-Mietzinse |
| `target_rent_start` | date |  | Gültig ab *(berechnet)* |
| `unit_ref` | char |  | Objektreferenz: Die vollständige Nummer; die Suche nimmt 12/101, 12-101 und 12 101. *(berechnet)* |
| `unit_type_has_ewid` | boolean |  | Objektart hat eine EWID: Eine Wohnung im eidgenössischen Gebäude- und Wohnungsregister (GWR). *(berechnet)* |
| `unit_type_id` | → `atrion.master.unit.type` | ja | Objektart |
| `unit_type_outdoor` | boolean |  | Objekt im Freien: Nicht in einem Gebäude, zum Beispiel ein Aussenparkplatz. *(berechnet)* |
| `usage_id` | → `atrion.master.unit.usage` | ja | Verwendung |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Leerstandsgrund: Grund des Leerstands heute; beim Anlegen der Grund des ersten Leerstands (Standard «Leerstand», «Erstvermietung» bei Neubau). *(berechnet)* |
| `vacant_since` | date |  | Leer seit *(berechnet)* |
| `value_quota` | float |  | Wertquote (‰): Anteil am Stockwerkeigentum, in Promille. |


### atrion.property.ownership

atrion: Eigentum an einer Liegenschaft. Modul `atrion_properties`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `date_end` | date |  | Eigentum bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Eigentum ab |
| `default_owner` | boolean |  | Vorgabe aus dem Mandat: Der Rechtsträger des Mandats, gesetzt beim Erfassen der Liegenschaft. Solange die Liegenschaft im Entwurf ist, ersetzt ihn die erste erfasste Eigentümerschaft. |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Grund des Endes: Verkauf, Erbgang, ... |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `is_lessor` | boolean |  | Vermieterschaft: Vermieterschaft in den Mietverträgen der Liegenschaft. |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(berechnet)* |
| `note` | char |  | Bemerkung |
| `party_id` | → `atrion.party` | ja | Eigentümerschaft: Eine Person, Firma oder Gemeinschaft. |
| `property_id` | → `atrion.property` | ja | Liegenschaft |
| `share` | float | ja | Anteil: Bruchteil zwischen 0 und 1, angezeigt in %; z. B. 0.5 für die Hälfte. |


### atrion.unit.ownership

atrion: Eigentümer eines Stockwerkobjekts. Modul `atrion_properties`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `date_end` | date |  | Eigentum bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Eigentum ab |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Grund des Endes: Verkauf, Erbgang, ... |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `note` | char |  | Bemerkung |
| `owner_occupied` | boolean |  | Wohnt selbst: Die Eigentümerschaft wohnt im Objekt. |
| `party_id` | → `atrion.party` | ja | Eigentümerschaft: Eine Person, Firma oder Gemeinschaft, z. B. ein Ehepaar. |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `share` | float | ja | Anteil: Bruchteil zwischen 0 und 1, angezeigt in %; 1, wenn die Partei das Objekt allein besitzt. |
| `unit_id` | → `atrion.unit` | ja | Objekt |


### atrion.unit.target.rent

atrion: Soll-Mietzins eines Objekts. Modul `atrion_properties`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `charges` | monetary |  | Nebenkosten: Nebenkosten pro Monat, akonto und pauschal. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Gültig bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Gültig ab |
| `gross` | monetary |  | Bruttomiete: Nettomiete und Nebenkosten pro Monat. |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `line_ids` | ⇇ `atrion.unit.target.rent.line` |  | Komponenten |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Nettomiete: Nettomiete pro Monat, Rabatte abgezogen. |
| `net_per_m2_year` | monetary |  | Netto pro m² und Jahr: Nettomiete eines Jahres geteilt durch die Fläche des Objekts; leer ohne Fläche. *(berechnet)* |
| `note` | char |  | Bemerkung |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `unit_id` | → `atrion.unit` | ja | Objekt |


### atrion.unit.target.rent.line

atrion: Komponente eines Soll-Mietzinses. Modul `atrion_properties`, erbt `atrion.rent.line.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `amount` | monetary | ja | Betrag pro Monat: CHF pro Monat, nie negativ: Ein Rabatt wird durch seine Komponente abgezogen. |
| `company_id` | → `res.company` |  | Firma |
| `component_id` | → `atrion.master.rent.component` | ja | Komponente |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `rent_id` | → `atrion.unit.target.rent` | ja | Soll-Mietzins |
| `sequence` | integer |  | Reihenfolge |


### atrion.unit.ancillary.room

atrion: Nebenraum eines Objekts. Modul `atrion_properties`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `area_m2` | float |  | Fläche (m²) |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `number` | char |  | Nummer: Nummer des Raums, z. B. K 05. |
| `property_id` | → `atrion.property` |  | Liegenschaft *(berechnet)* |
| `room_type_id` | → `atrion.master.ancillary.room.type` | ja | Art |
| `room_unit_id` | → `atrion.unit` |  | Objekt des Raums: Wenn der Raum selbst ein Objekt ist, z. B. ein Keller der Art Nebenraum. |
| `sequence` | integer |  | Reihenfolge |
| `unit_id` | → `atrion.unit` | ja | Objekt |


### atrion.unit.external.number

atrion: externe Nummer eines Objekts. Modul `atrion_properties`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `date_end` | date |  | Bis: Leer, solange die Nummer gilt. |
| `date_start` | date |  | Ab |
| `kind_code` | char |  | Code der Art: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `kind_id` | → `atrion.master.external.number.kind` | ja | Art |
| `number` | char | ja | Nummer |
| `provider_id` | → `atrion.party` |  | Anbieter: Wer die Nummer vergeben hat, z. B. die Ablesefirma. |
| `unit_id` | → `atrion.unit` | ja | Objekt |


### atrion.unit.key.override

atrion: Übersteuerung eines Verteilschlüssels eines Objekts. Modul `atrion_properties`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `date_end` | date |  | Bis: Leer, solange die Übersteuerung gilt; danach gilt wieder die Vorgabe. |
| `date_start` | date | ja | Ab |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `key_id` | → `atrion.master.allocation.key` | ja | Schlüssel |
| `note` | char |  | Grund: Warum der Wert von der Vorgabe abweicht. |
| `unit_id` | → `atrion.unit` | ja | Objekt |
| `value` | float | ja | Wert |


### atrion.property.mortgage

atrion: Hypothek einer Liegenschaft. Modul `atrion_properties`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `amount` | monetary | ja | Betrag |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `collateral` | char |  | Grundpfand: Schuldbrief oder andere Sicherheit im Grundbuch, z. B. Register-Schuldbrief CHF 2’000’000, 1. Rang. |
| `company_id` | → `res.company` |  | Firma |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Bis: Ende der Laufzeit; leer bei einer Hypothek ohne feste Laufzeit. |
| `date_start` | date | ja | Ab |
| `interest_rate` | float |  | Zinssatz (%): Zinssatz pro Jahr in Prozent, z. B. 1.85; bei einer SARON-Hypothek die Marge. |
| `lender_id` | → `atrion.party` | ja | Geldgeber: Wer das Geld leiht, meist eine Bank. |
| `mortgage_type_id` | → `atrion.master.mortgage.type` | ja | Art |
| `note` | char |  | Bemerkung |
| `notice_months` | integer |  | Kündigungsfrist (Monate): Bei einer Hypothek ohne feste Laufzeit, z. B. 3 oder 6. |
| `property_id` | → `atrion.property` | ja | Liegenschaft |


## Mietverträge

Ein Mietvertrag gilt für genau ein Objekt; `main_lease_id` verknüpft zum Beispiel einen Parkplatz mit der Wohnung. Mietpartei, Mietzins, Kaution, Bürgschaft und Kündigung sind eigene Modelle mit eigenem Verlauf. `atrion.occupancy` und `atrion.rent.roll` sind Ansichten der Datenbank: Sie zeigen, was aus Verträgen und Objekten folgt, und lassen sich nicht schreiben.

### atrion.lease

atrion: Mietvertrag. Modul `atrion_contracts, atrion_documents, atrion_lease_forms`, erbt `atrion.chosen.mandates.mixin`, `atrion.documents.mixin`, `atrion.import.mixin`, `atrion.lifecycle.mixin`, `atrion.public.id.mixin`, `atrion.vat.option.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `activated` | boolean |  | Wurde aktiviert: Auch nach dem Ende und im Archiv; ein als Entwurf archivierter Vertrag lief nie. |
| `active` | boolean |  | Aktiv |
| `agreements` | html |  | Besondere Vereinbarungen |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_document_count` | integer |  | Anzahl Dokumente *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `correspondence_address` | text |  | Adresse für Briefe *(berechnet)* |
| `correspondence_contact_for_id` | → `atrion.party` |  | Kontakt für Briefe gilt für: Die Mietpartei, für die der Kontakt gewählt wurde: Eine spätere Mietpartei übernimmt ihn nicht. |
| `correspondence_contact_id` | → `res.partner` |  | Kontakt für Briefe |
| `correspondence_to` | selection | ja | Briefe an: Die Adresse der Liegenschaft gilt vom Mietbeginn bis zum Vertragsende. |
| `covered_by_deposit_ids` | ⇄ `atrion.lease.deposit` |  | Durch Kautionen abgedeckt |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Mietende: Der letzte Tag, sobald er aus einer Kündigung bekannt ist. |
| `date_fixed_end` | date |  | Befristet bis: Leer: unbefristet. |
| `date_signed` | date |  | Vertragsdatum: Wann der Vertrag unterzeichnet wurde. |
| `date_start` | date | ja | Mietbeginn |
| `deposit_ids` | ⇇ `atrion.lease.deposit` |  | Kautionen |
| `deposit_to_release` | boolean |  | Kaution freizugeben *(berechnet)* |
| `family_home` | boolean |  | Familienwohnung: Wohnung einer Familie: Eine Kündigung braucht die Zustimmung beider Ehe- oder eingetragenen Partner und wird beiden einzeln zugestellt (Art. 266m und 266n OR). |
| `furnished_room` | boolean |  | Möbliertes Zimmer: Ein einzeln vermietetes möbliertes Zimmer: Zwei Wochen Kündigungsfrist genügen (Art. 266e OR). |
| `guarantee_ids` | ⇇ `atrion.lease.guarantee` |  | Bürgschaften |
| `initial_form_document_id` | → `documents.document` |  | Abgelegtes Formular *(berechnet)* |
| `initial_form_first_letting` | boolean |  | Erstvermietung: Das Objekt war noch nie vermietet: Es gibt keinen bisherigen Mietzins. |
| `initial_form_gross` | monetary |  | Bruttomietzins auf dem Formular |
| `initial_form_handed_over_on` | date |  | Übergeben am: Tag, an dem die Mieterschaft das amtliche Formular erhalten hat: spätestens bei der Übergabe des Objekts. |
| `initial_form_improvements` | boolean |  | Erhöhung wegen Verbesserungen: Der Mietzins steigt wegen wertvermehrender Verbesserungen. |
| `initial_form_increase_reason` | text |  | Begründung der Erhöhung: Nötig, wenn der Anfangsmietzins höher ist als der bisherige, und bei einer Erstvermietung. In der Sprache des Formulars. |
| `initial_form_late` | boolean |  | Zu spät übergeben *(berechnet)* |
| `initial_form_net` | monetary |  | Nettomietzins auf dem Formular |
| `initial_form_previous_advance` | monetary |  | Bisherige Nebenkosten akonto |
| `initial_form_previous_cost_level` | date |  | Kostenstand des bisherigen Mietzinses: Kostensteigerungen sind bis zu diesem Tag ausgeglichen. |
| `initial_form_previous_flat` | monetary |  | Bisherige Nebenkosten pauschal |
| `initial_form_previous_index_id` | → `l10n_ch.price.index` |  | Preisindex des bisherigen Mietzinses |
| `initial_form_previous_lease_id` | → `atrion.lease` |  | Bisheriger Mietvertrag: Der Mietvertrag des Objekts vor diesem; das Formular übernimmt dessen letzten Mietzins. *(berechnet)* |
| `initial_form_previous_net` | monetary |  | Bisheriger Nettomietzins |
| `initial_form_previous_rate` | float |  | Referenzzinssatz des bisherigen Mietzinses (%) |
| `initial_form_previous_since` | date |  | Bisheriger Mietzins seit |
| `initial_form_previous_until` | date |  | Bisheriger Mietzins bis |
| `initial_form_reason` | selection |  | Warum zu prüfen *(berechnet)* |
| `initial_form_reservations` | text |  | Vorbehalte: Für spätere Erhöhungen, aus dem bisherigen Mietvertrag oder der letzten Anpassung. |
| `initial_form_state` | selection |  | Amtliches Formular: Amtliches Formular für den Anfangsmietzins (Art. 270 Abs. 2 OR). Überholt: Der Anfangsmietzins ist ein anderer als auf dem abgelegten Formular. *(berechnet)* |
| `initial_form_subsidies` | selection |  | Förderbeiträge für Verbesserungen: Nur wenn der Mietzins wegen wertvermehrender Verbesserungen steigt: ob Förderbeiträge bezogen wurden. |
| `invoice_address` | text |  | Adresse für Rechnungen *(berechnet)* |
| `invoice_contact_for_id` | → `atrion.party` |  | Kontakt für Rechnungen gilt für: Die Mietpartei, für die der Kontakt gewählt wurde: Eine spätere Mietpartei übernimmt ihn nicht. |
| `invoice_contact_id` | → `res.partner` |  | Kontakt für Rechnungen |
| `invoice_to` | selection | ja | Rechnungen an: Adresse der Mietpartei: ihre Rechnungsadresse, sonst dorthin, wohin die Briefe gehen. |
| `joint_liability` | boolean |  | Solidarhaftung: Die Mitglieder einer Gemeinschaft, z. B. eines Ehepaars, haften je für den ganzen Mietzins. |
| `lease_type_code` | char |  | Code der Vertragsart: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `lease_type_id` | → `atrion.master.lease.type` | ja | Vertragsart: Ohne Angabe Vorschlag aus Art und Nutzung des Objekts. |
| `lessor_id` | → `atrion.party` |  | Vermieterschaft: Eigentümerschaft der Liegenschaft, die bei Mietbeginn vermietet. *(berechnet)* |
| `main_lease_id` | → `atrion.lease` |  | Hauptvertrag: Der Vertrag, zu dem dieser gehört, z. B. jener der Wohnung bei einem Parkplatz. |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `min_end_landlord` | date |  | Mindestdauer Vermieterschaft bis: Mindestdauer: Die Vermieterschaft kann den Vertrag frühestens auf diesen Tag beenden. |
| `min_end_tenant` | date |  | Mindestdauer Mietpartei bis: Mindestdauer: Die Mietpartei kann den Vertrag frühestens auf diesen Tag beenden. |
| `note` | text |  | Bemerkung |
| `notice_dates` | char |  | Kündigungstermine: Tage des Jahres, auf die gekündigt werden kann, z. B. 31.3., 30.6., 30.9.; leer: jedes Monatsende. |
| `notice_months` | integer |  | Kündigungsfrist (Monate): Vorschlag aus der Vertragsart. |
| `notice_weeks` | integer |  | Kündigungsfrist (Wochen): Anstelle von Monaten, z. B. für einen Parkplatz. |
| `number` | char |  | Nummer: Nummer des Objekts und Laufnummer, z. B. 12/101-3 für den dritten Vertrag. Wird nie neu vergeben und bleibt, wenn die Objektnummer ändert. |
| `occupancy_ids` | ⇇ `atrion.occupancy` |  | Belegung |
| `persons` | integer |  | Anzahl Personen |
| `previous_tenant_number` | char |  | Bisherige Mieternummer: Nummer der Mietpartei im Altsystem, nur zum Suchen. |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `purpose` | char |  | Gebrauchszweck |
| `rent_ids` | ⇇ `atrion.lease.rent` |  | Mietzinse |
| `rent_step_warning` | text |  | Im Voraus vereinbarte Mietzinse: Warum die im Voraus vereinbarten Erhöhungen nicht gültig wären (Art. 269c OR). *(berechnet)* |
| `room_ids` | ⇇ `atrion.lease.room` |  | Nebenräume zur alleinigen Benützung |
| `secondary_lease_ids` | ⇇ `atrion.lease` |  | Verknüpfte Verträge |
| `separately_terminable` | boolean |  | Separat kündbar: Ob dieser Nebenvertrag ohne den Hauptvertrag enden kann. |
| `several_liable` | boolean |  | Mehrere Haftende: Die Mietpartei hat mehrere Mitglieder, die solidarisch haften, oder es gibt eine Bürgschaft. *(berechnet)* |
| `shared_facility_ids` | ⇄ `atrion.master.shared.facility` |  | Zur Mitbenützung |
| `state` | selection | ja | Status |
| `tenancy_ids` | ⇇ `atrion.lease.tenancy` |  | Mietparteien |
| `tenant_id` | → `atrion.party` |  | Mietpartei: Die Mietpartei heute; vor Mietbeginn die erste, nach Mietende die letzte. *(berechnet)* |
| `tenant_membership_ids` | ⇄ `atrion.party.membership` |  | Mitglieder: Wer heute zur Mietpartei gehört, vor Mietbeginn am ersten Tag. *(berechnet)* |
| `tenant_type_code` | char |  | Art der Mietpartei: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `tenant_uid` | char |  | UID der Mietpartei: Unternehmens-Identifikationsnummer, CHE-123.456.789. Gespeichert in der Kennung CH_EN. *(berechnet)* |
| `termination_hint` | text |  | Hinweis zu den verbundenen Verträgen: Welcher verbundene Vertrag nach einer Kündigung allein weiterläuft. *(berechnet)* |
| `termination_id` | → `atrion.lease.termination` |  | Kündigung: Die geltende Kündigung; leer, wenn es keine gibt oder sie zurückgezogen ist. *(berechnet)* |
| `termination_ids` | ⇇ `atrion.lease.termination` |  | Kündigungen |
| `unit_address_proposed` | boolean |  | Adresse der Liegenschaft vorgeschlagen: Die Mietpartei wohnt seit Mietbeginn in der Liegenschaft, aber die Briefe gehen an eine andere Adresse. *(berechnet)* |
| `unit_id` | → `atrion.unit` | ja | Objekt |
| `unit_name` | char |  | Bezeichnung des Objekts |
| `unit_note` | text |  | Notiz zum Objekt |
| `vat_option` | boolean |  | MWST-Option: Heute für die MWST optiert: Der Mietvertrag läuft, und er und seine Liegenschaft sind optiert. *(berechnet)* |
| `vat_option_end` | date |  | MWST optiert bis |
| `vat_option_possible` | boolean |  | MWST-Option möglich *(berechnet)* |
| `vat_option_start` | date |  | MWST optiert ab: Vorschlag aus der Liegenschaft: der Beginn des Mietvertrags, wenn die Liegenschaft an diesem Tag für die MWST optiert ist. Nicht für Wohnraum. |


### atrion.lease.tenancy

atrion: Mietpartei eines Vertrags. Modul `atrion_contracts`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `date_end` | date |  | Mietpartei bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Mietpartei ab |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `is_first` | boolean |  | Erste Mietpartei *(berechnet)* |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `party_id` | → `atrion.party` | ja | Mietpartei: Eine Person, eine Firma oder eine Gemeinschaft, z. B. ein Ehepaar. |
| `reason` | char |  | Grund: Warum der Vertrag auf diese Mietpartei überging, z. B. Trennung. |


### atrion.lease.rent

atrion: Mietzins eines Vertrags. Modul `atrion_contracts`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.lease.rent.basis.mixin`, `atrion.public.id.mixin`, `atrion.rent.mixin`, `atrion.time.slice.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv: Nicht aktiv: für einen Tag nach dem Vertragsende geplant. |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `charges` | monetary |  | Nebenkosten: Nebenkosten pro Monat, akonto und pauschal. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `cost_date` | date |  | Kostenstand: Bis zu diesem Tag sind Kostensteigerungen im Mietzins berücksichtigt. |
| `cost_date_possible` | date |  | Möglicher Kostenstand |
| `cost_ids` | ⇇ `atrion.lease.rent.cost` |  | Im Vertrag genannte Nebenkosten |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Gültig bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Gültig ab |
| `due_label` | char |  | Fälligkeit *(berechnet)* |
| `due_months` | char |  | Fällig in den Monaten: Z. B. 1, 4, 7, 10; leer: jeden Monat. |
| `gross` | monetary |  | Bruttomiete: Nettomiete und Nebenkosten pro Monat. |
| `has_reservation` | boolean |  | Mit Vorbehalt |
| `index_base_month` | date |  | Indexbasis: Der Monat, dessen Index 100 Punkte beträgt. |
| `index_base_month_possible` | date |  | Mögliche Indexbasis |
| `index_label` | char |  | Landesindex der Konsumentenpreise *(berechnet)* |
| `index_label_possible` | char |  | Möglicher Landesindex *(berechnet)* |
| `index_month` | date |  | Indexmonat: Monat des Landesindexes, auf dem der Mietzins beruht. |
| `index_month_possible` | date |  | Möglicher Indexmonat |
| `index_value` | float |  | Indexstand |
| `index_value_possible` | float |  | Möglicher Indexstand |
| `is_contested` | boolean |  | Angefochten: Die Mietpartei ficht diesen Mietzins an. |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `is_proposal` | boolean |  | Vorgeschlagen: Aus dem Soll-Mietzins des Objekts übernommen, noch nicht geprüft. |
| `is_step` | boolean |  | Im Voraus vereinbart: Eine Stufe einer Staffelmiete, die der Vertrag selbst festlegt (Art. 269c OR). |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `lease_state` | selection |  | Status des Mietvertrags *(berechnet)* |
| `line_ids` | ⇇ `atrion.lease.rent.line` |  | Komponenten |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Nettomiete: Nettomiete pro Monat, Rabatte abgezogen. |
| `net_per_m2_year` | monetary |  | Netto pro m² und Jahr: Nettomiete eines Jahres geteilt durch die Fläche des Objekts; leer ohne Fläche. *(berechnet)* |
| `note` | char |  | Bemerkung |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `reason` | selection | ja | Grund |
| `reference_rate` | float |  | Referenzzinssatz (%): Hypothekarischer Referenzzinssatz, auf dem der Mietzins beruht. |
| `reference_rate_possible` | float |  | Möglicher Referenzzinssatz (%): Nur, wenn er von dem abweicht, auf dem der Mietzins beruht. |
| `reservation` | text |  | Vorbehalt: Was sich der Vermieter vorbehält, in Franken oder in Prozenten des Mietzinses (Art. 18 VMWG). |
| `reservation_notice` | text |  | Vorbehalt des Vermieters: Wo mehr möglich wäre, als der Mietzins ausschöpft. *(berechnet)* |
| `state` | selection | ja | Status |
| `step_warning` | text |  | Im Voraus vereinbarte Mietzinse: Warum die im Voraus vereinbarten Erhöhungen nicht gültig wären (Art. 269c OR). *(berechnet)* |
| `target_difference` | monetary |  | Differenz zum Soll-Mietzins: Nettomiete abzüglich jener des Soll-Mietzinses bei Mietbeginn; nur beim ersten Mietzins. *(berechnet)* |
| `unit_id` | → `atrion.unit` |  | Objekt |


### atrion.lease.rent.line

atrion: Komponente des Vertragsmietzinses. Modul `atrion_contracts`, erbt `atrion.rent.line.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `amount` | monetary | ja | Betrag pro Monat: CHF pro Monat, nie negativ: Ein Rabatt wird durch seine Komponente abgezogen. |
| `company_id` | → `res.company` |  | Firma |
| `component_id` | → `atrion.master.rent.component` | ja | Komponente |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `rent_id` | → `atrion.lease.rent` | ja | Mietzins |
| `sequence` | integer |  | Reihenfolge |


### atrion.lease.rent.cost

atrion: im Vertrag genannte Nebenkostenart. Modul `atrion_contracts`, erbt `atrion.rent.part.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `billing` | selection | ja | Abrechnung: Akonto mit jährlicher Abrechnung oder pauschal. |
| `company_id` | → `res.company` |  | Firma |
| `cost_id` | → `atrion.master.ancillary.cost` | ja | Nebenkostenart |
| `rent_id` | → `atrion.lease.rent` | ja | Mietzins |
| `sequence` | integer |  | Reihenfolge |


### atrion.lease.deposit

atrion: Kaution eines Mietvertrags. Modul `atrion_contracts`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `account_number` | char |  | IBAN oder Konto |
| `active` | boolean |  | Aktiv |
| `amount_agreed` | monetary | ja | Vereinbarter Betrag: Bei Wohnungen höchstens drei Bruttomietzinse der abgedeckten Verträge; Anteilscheine einer Genossenschaft zählen nicht mit. |
| `amount_landlord` | monetary |  | An die Vermieterschaft |
| `amount_paid` | monetary |  | Geleisteter Betrag |
| `amount_tenant` | monetary |  | An die Mietpartei |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `covered_lease_ids` | ⇄ `atrion.lease` |  | Deckt auch ab: Mit diesem Vertrag verknüpfte Verträge, die die Kaution auch abdeckt, z. B. jener des Parkplatzes. |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_paid` | date |  | Geleistet am: Datum der letzten Zahlung oder der Garantie. |
| `date_released` | date |  | Kaution freigegeben am |
| `deposit_type` | selection | ja | Art: Geld oder Wertpapiere gehören bei einer Bank auf ein Konto oder Depot auf den Namen der Mietpartei (Art. 257e Abs. 1 OR), auch eine Barkaution. |
| `has_linked_leases` | boolean |  | Hat verknüpfte Verträge *(berechnet)* |
| `institution_id` | → `atrion.party` |  | Bank oder Versicherung |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `lease_state` | selection |  | Status des Mietvertrags *(berechnet)* |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `note` | text |  | Bemerkung |
| `outstanding` | boolean |  | Kaution ausstehend: Der Mietvertrag läuft oder beginnt bald und die Kaution ist nicht vollständig geleistet. *(berechnet)* |
| `policy_number` | char |  | Policen- oder Garantienummer |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `state` | selection |  | Status |
| `tenant_id` | → `atrion.party` |  | Mietpartei: Die Mietpartei heute; vor Mietbeginn die erste, nach Mietende die letzte. *(berechnet)* |
| `to_release` | boolean |  | Kaution freizugeben: Der Mietvertrag ist beendet und das Geleistete noch nicht freigegeben. Anteilscheine werden nach den Statuten der Genossenschaft zurückbezahlt. *(berechnet)* |
| `unit_id` | → `atrion.unit` |  | Objekt *(berechnet)* |


### atrion.lease.guarantee

atrion: Bürgschaft eines Mietvertrags. Modul `atrion_contracts`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `amount` | monetary |  | Betrag: Bis zu welchem Betrag gebürgt wird; 0, wenn kein Betrag vereinbart ist. |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `correction_note` | text |  | Korrekturvermerk |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Gültig bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Gültig ab |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `note` | char |  | Bemerkung |
| `party_id` | → `atrion.party` | ja | Bürgschaft durch: Die Person, Firma oder Gemeinschaft, die für die Mietpartei bürgt; nicht die Mietpartei selbst. |


### atrion.lease.termination

atrion: Kündigung eines Vertrags. Modul `atrion_contracts`, erbt `atrion.import.mixin`, `atrion.never.delete.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `address_ids` | ⇄ `res.partner` |  | Neue Adressen |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `date_earliest` | date |  | Nächster ordentlicher Termin: Erster möglicher Tag nach Kündigungsfrist, Kündigungsterminen und Mindestdauer. |
| `date_end` | date | ja | Gekündigt auf: Letzter Tag des Vertrags. |
| `date_received` | date |  | Eingegangen am: Tag, an dem die Kündigung eingegangen ist; ab ihm läuft die Kündigungsfrist. Im gegenseitigen Einvernehmen: der Tag der Vereinbarung. |
| `date_received_partner` | date |  | Eingang bei der Partnerin oder beim Partner am: Wohnung einer Familie: Die Vermieterschaft stellt die Kündigung beiden Ehe- oder eingetragenen Partnern separat zu (Art. 266n OR). |
| `date_returned` | date |  | Objekt zurückgegeben am |
| `date_sent` | date |  | Versandt am |
| `date_withdrawn` | date |  | Zurückgezogen am |
| `justification` | char |  | Begründung |
| `kind` | selection | ja | Art |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `official_form` | selection |  | Amtliches Formular verwendet: Die Vermieterschaft kündigt Wohn- und Geschäftsräume mit dem Formular des Kantons, sonst ist die Kündigung nichtig (Art. 266l und 266o OR). |
| `partner_consent` | selection |  | Zustimmung der Partnerin oder des Partners: Wohnung einer Familie: Die Mietpartei kündigt nur mit der ausdrücklichen Zustimmung der Ehe- oder eingetragenen Partnerin oder des Partners (Art. 266m OR). |
| `reason_id` | → `atrion.master.lease.termination.reason` | ja | Kündigungsgrund |
| `terminated_by` | selection | ja | Gekündigt durch |
| `withdrawal_reason` | char |  | Grund des Rückzugs |


### atrion.lease.room

atrion: Nebenraum im Mietvertrag. Modul `atrion_contracts`, erbt `atrion.import.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `area_m2` | float |  | Fläche (m²) |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `company_id` | → `res.company` |  | Firma |
| `lease_id` | → `atrion.lease` | ja | Mietvertrag |
| `number` | char |  | Nummer: Nummer des Raums, z. B. K 05. |
| `room_type_id` | → `atrion.master.ancillary.room.type` | ja | Art |
| `sequence` | integer |  | Reihenfolge |


### atrion.lease.deadline

atrion: Frist eines Vertrags. Modul `atrion_contracts`, erbt `atrion.chosen.mandates.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `company_id` | → `res.company` |  | Firma |
| `date` | date |  | Datum |
| `kind` | selection |  | Art |
| `lease_id` | → `atrion.lease` |  | Mietvertrag |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `tenant_id` | → `atrion.party` |  | Mietpartei: Die Mietpartei heute; vor Mietbeginn die erste, nach Mietende die letzte. *(berechnet)* |
| `unit_id` | → `atrion.unit` |  | Objekt |


### atrion.occupancy

atrion: Belegung eines Objekts. Modul `atrion_contracts, atrion_properties`, erbt `atrion.chosen.mandates.mixin`, `atrion.import.mixin`, `atrion.public.id.mixin`, `atrion.time.slice.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `available_from` | date |  | Frei ab: Ab wann das Objekt vermietet werden kann, für die Vermarktung. |
| `company_id` | → `res.company` |  | Firma |
| `counts_vacant` | boolean |  | Zählt als Leerstand: Zählt in die Leerstandsquote. *(berechnet)* |
| `date_end` | date |  | Gültig bis: Letzter gültiger Tag; leer, solange offen. |
| `date_start` | date | ja | Gültig ab |
| `duration_days` | integer |  | Dauer (Tage): Tage bis heute oder bis zum Ende. *(berechnet)* |
| `is_current` | boolean |  | Aktuell: Gilt heute. *(berechnet)* |
| `kind` | selection | ja | Art: Was das Objekt belegt: nichts (Leerstand) oder ein Mietvertrag. |
| `lease_id` | → `atrion.lease` |  | Mietvertrag |
| `mandate_id` | → `atrion.mandate` |  | Mandat *(berechnet)* |
| `note` | char |  | Bemerkung |
| `origin` | selection | ja | Herkunft: Wie die Belegung entstand. |
| `planned_end` | date |  | Befristet bis: Befristeter Leerstand, z. B. Umbau bis 30. Juni. |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `unit_id` | → `atrion.unit` | ja | Objekt |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Leerstandsgrund |


### atrion.rent.roll

atrion: Mieterspiegel. Modul `atrion_contracts`, erbt `atrion.chosen.mandates.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `area_m2` | float |  | Fläche (m²) |
| `atrion_chosen_mandate` | boolean |  | In den gewählten Mandaten: Gehört zu einem oben rechts gewählten Mandat; ist keines gewählt, jeder Datensatz. *(berechnet)* |
| `charges` | monetary |  | Nebenkosten |
| `company_id` | → `res.company` |  | Firma |
| `currency_id` | → `res.currency` |  | Währung *(berechnet)* |
| `date_end` | date |  | Gekündigt auf |
| `date_start` | date |  | Mietbeginn |
| `day` | date |  | Stichtag |
| `difference` | monetary |  | Abweichung vom Soll-Mietzins: Nettomiete minus Soll-Nettomiete; leer, wenn eine davon fehlt. |
| `gross` | monetary |  | Bruttomiete |
| `lease_id` | → `atrion.lease` |  | Mietvertrag |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `net` | monetary |  | Nettomiete |
| `net_per_m2_year` | monetary |  | Netto pro m² und Jahr |
| `number` | char |  | Objektnummer |
| `number_sort` | integer |  | Nummer (zum Sortieren) |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `reference_rate` | float |  | Referenzzinssatz (%) |
| `rent_id` | → `atrion.lease.rent` |  | Mietzins |
| `rooms` | float |  | Zimmer |
| `state` | selection |  | Status |
| `target_net` | monetary |  | Soll-Nettomiete |
| `target_rent_id` | → `atrion.unit.target.rent` |  | Soll-Mietzins |
| `tenant_id` | → `atrion.party` |  | Mietpartei |
| `tenant_since` | date |  | Mietpartei seit |
| `unit_id` | → `atrion.unit` |  | Objekt |
| `unit_type_id` | → `atrion.master.unit.type` |  | Objektart |
| `vacancy_reason_id` | → `atrion.master.vacancy.reason` |  | Leerstandsgrund |
| `vacant_since` | date |  | Leer seit |


## Kantonale Formulare

Die amtlichen Formulare für den Anfangsmietzins und die Regeln, wo sie Pflicht sind: je Kanton, Bezirk oder Gemeinde und Nutzung, mit Beginn und Ende.

### atrion.lease.form

atrion: kantonales Formular Anfangsmietzins. Modul `atrion_lease_forms`, erbt `atrion.master.locked.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `approved_on` | date |  | Genehmigt am: Tag, an dem der Kanton das eigene Formular von atrion genehmigt hat; vorher wird es nicht verwendet. |
| `canton_id` | → `res.country.state` | ja | Kanton |
| `checksum` | char | ja | SHA-256: Der amtlichen Datei; eine andere wird nicht verwendet. |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `delivery` | selection | ja | Lieferung: Ob die Datei mit atrion kommt, bis zur Zustimmung des Kantons auf den Server gelegt werden muss oder ein eigenes Formular von atrion ist, das der Kanton genehmigen muss. |
| `file_name` | char | ja | Dateiname |
| `file_state` | selection |  | Datei auf diesem Server *(berechnet)* |
| `language` | selection | ja | Sprache |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `sequence` | integer |  | Reihenfolge |
| `source_url` | char | ja | Quelle |
| `valid_from` | date | ja | Gültig ab: Für Verträge, die ab diesem Tag unterzeichnet werden. |
| `valid_to` | date |  | Gültig bis: Letzter Tag der Unterzeichnung; leer, solange es keine neuere Version gibt. |
| `version` | char | ja | Version: Wie das Formular oder der Kanton sie nennt. |


### atrion.lease.form.duty

atrion: Formularpflicht Anfangsmietzins. Modul `atrion_lease_forms`, erbt `atrion.master.locked.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `canton_id` | → `res.country.state` | ja | Kanton |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `district_bfs` | integer |  | Bezirk (BFS-Nummer): Leer: jeder Bezirk. |
| `district_id` | → `l10n_ch.district` |  | Bezirk *(berechnet)* |
| `form_state` | selection |  | Formular heute *(berechnet)* |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `municipality_bfs` | integer |  | Gemeinde (BFS-Nummer): Leer: jede Gemeinde. |
| `municipality_id` | → `l10n_ch.municipality` |  | Gemeinde *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `rooms_from` | integer |  | Zimmer von: Halbe Zimmer zählen nicht: 3.5 Zimmer sind 3. |
| `rooms_to` | integer |  | Zimmer bis |
| `sequence` | integer |  | Reihenfolge |
| `source` | char | ja | Rechtsquelle |
| `source_url` | char | ja | Quelle |
| `usage_id` | → `atrion.master.unit.usage` | ja | Verwendung |
| `valid_from` | date |  | Unterzeichnet ab: Erster Tag der Unterzeichnung; leer: vor Beginn der Liste von atrion. |
| `valid_to` | date |  | Unterzeichnet bis: Letzter Tag der Unterzeichnung; leer: bis der Kanton es ändert. |
| `yearly` | boolean |  | Jährlich beschlossen |


## Dokumente

Die Dateien selbst liegen in Odoos `documents.document`. atrion ergänzt Dokumentart, Bezug zu Datensätzen, benötigte und fehlende Dokumente, Vorlagen mit freigegebenen Versionen und Beilagen.

### atrion.document.type

atrion: Dokumentart. Modul `atrion_documents`, erbt `atrion.master.locked.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `allow_building` | boolean |  | Gebäude |
| `allow_lease` | boolean |  | Mietvertrag |
| `allow_mandate` | boolean |  | Mandat |
| `allow_party` | boolean |  | Partei |
| `allow_property` | boolean |  | Liegenschaft |
| `allow_unit` | boolean |  | Objekt |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `has_validity` | boolean |  | Hat eine Gültigkeit: Dokumente dieser Art enden meist an einem Datum, z. B. ein Vertrag oder eine Police. |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `needs_level` | selection |  | Braucht: Der Datensatz, bei dem ein hereinkommendes Dokument abgelegt werden muss, z.B. eine Kündigung bei einem Objekt; leer: irgendein Datensatz. |
| `needs_party` | boolean |  | Braucht eine Partei: Z.B. eine Kündigung, aber nicht eine Versicherungspolice. |
| `retention_years` | integer | ja | Aufbewahrung (Jahre): Volle Jahre, die ein Dokument nach seinem Datum, seiner Gültigkeit und seiner Ablage aufbewahrt wird; die Aufbewahrung des Mandats gilt, wo sie länger ist. 0: dauerhaft. |
| `sequence` | integer |  | Reihenfolge |


### atrion.document.link

atrion: Datensatz, zu dem ein Dokument gehört. Modul `atrion_documents`, erbt `atrion.history.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `company_id` | → `res.company` |  | Firma |
| `document_id` | → `documents.document` | ja | Dokument |
| `name` | char |  | Name *(berechnet)* |
| `res_id` | many2one_reference | ja | Datensatz |
| `res_model` | char | ja | Modell |


### atrion.document.target

atrion: benötigtes Dokument. Modul `atrion_documents`, erbt `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `document_type_id` | → `atrion.document.type` | ja | Dokumentart |
| `has_validity` | boolean |  | Hat eine Gültigkeit: Dokumente dieser Art enden meist an einem Datum, z. B. ein Vertrag oder eine Police. *(berechnet)* |
| `kind` | selection | ja | Datensatzart |
| `notice_days` | integer | ja | Vorlauf (Tage): Wie viele Tage vor dem Ende der Gültigkeit atrion nach dem nächsten Dokument fragt. |
| `sequence` | integer |  | Reihenfolge |


### atrion.document.gap

atrion: fehlendes Dokument. Modul `atrion_documents`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `company_id` | → `res.company` |  | Firma |
| `deadline` | date |  | Frist |
| `document_id` | → `documents.document` |  | Letztes Dokument |
| `document_type_id` | → `atrion.document.type` |  | Dokumentart |
| `kind` | selection |  | Datensatzart |
| `mandate_id` | → `atrion.mandate` |  | Mandat |
| `property_id` | → `atrion.property` |  | Liegenschaft |
| `record_name` | char |  | Datensatz *(berechnet)* |
| `requestee_id` | → `res.partner` |  | Angefordert bei |
| `res_id` | integer |  | ID des Datensatzes |
| `state` | selection |  | Status |
| `target_id` | → `atrion.document.target` |  | Benötigtes Dokument |
| `valid_until` | date |  | Gültig bis |


### atrion.document.template

atrion: Dokumentvorlage. Modul `atrion_documents`, erbt `atrion.archive.mixin`, `atrion.document.template.content`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `body_de` | html |  | Text (Deutsch): HTML. Ein Platzhalter ist <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, ein Abschnitt, der nur erscheint, wenn KEY einen Wert hat oder zutrifft, ist <div class="o_atrion_section" data-oe-expression="KEY">…</div>; die Schlüssel liefert document_template.placeholders. |
| `body_en` | html |  | Text (Englisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `body_fr` | html |  | Text (Französisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `body_it` | html |  | Text (Italienisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `document_type_id` | → `atrion.document.type` | ja | Dokumentart |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Beilagen: PDF-Dateien, die auf den Text folgen, z. B. Allgemeine Bedingungen; der Text nennt sie mit dem Platzhalter document.enclosures. |
| `layout` | selection | ja | Layout |
| `lease_type_ids` | ⇄ `atrion.master.lease.type` |  | Für Vertragsarten: Die Verträge, für die die Vorlage angeboten wird; leer: alle. |
| `model` | selection | ja | Vorlage für: Die Art von Datensatz, mit dem die Vorlage gefüllt wird; sie bestimmt die Platzhalter. |
| `name` | char | ja | Name |
| `released_version_id` | → `atrion.document.template.version` |  | In Gebrauch *(berechnet)* |
| `state` | selection | ja | Status |
| `subject_de` | char |  | Betreff (Deutsch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_en` | char |  | Betreff (Englisch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_fr` | char |  | Betreff (Französisch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_it` | char |  | Betreff (Italienisch): Titel des Dokuments; ohne Angabe der Name. |
| `version` | integer | ja | Version: Nummer des Arbeitstexts; eine Änderung nach der Freigabe beginnt die nächste. |
| `version_ids` | ⇇ `atrion.document.template.version` |  | Freigegebene Versionen |


### atrion.document.template.version

atrion: freigegebene Version einer Dokumentvorlage. Modul `atrion_documents`, erbt `atrion.document.template.content`, `atrion.history.mixin`, `atrion.never.delete.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `body_de` | html |  | Text (Deutsch): HTML. Ein Platzhalter ist <span class="o_atrion_placeholder" data-oe-expression="KEY"></span>, ein Abschnitt, der nur erscheint, wenn KEY einen Wert hat oder zutrifft, ist <div class="o_atrion_section" data-oe-expression="KEY">…</div>; die Schlüssel liefert document_template.placeholders. |
| `body_en` | html |  | Text (Englisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `body_fr` | html |  | Text (Französisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `body_it` | html |  | Text (Italienisch): Wie der deutsche Text; ist er leer, gilt der deutsche. |
| `document_type_id` | → `atrion.document.type` | ja | Dokumentart |
| `enclosure_ids` | ⇄ `atrion.document.enclosure` |  | Beilagen: PDF-Dateien, die auf den Text folgen, z. B. Allgemeine Bedingungen; der Text nennt sie mit dem Platzhalter document.enclosures. |
| `layout` | selection | ja | Layout |
| `model` | selection | ja | Vorlage für: Die Art von Datensatz, mit dem die Vorlage gefüllt wird; sie bestimmt die Platzhalter. |
| `name` | char | ja | Name |
| `number` | integer | ja | Version |
| `subject_de` | char |  | Betreff (Deutsch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_en` | char |  | Betreff (Englisch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_fr` | char |  | Betreff (Französisch): Titel des Dokuments; ohne Angabe der Name. |
| `subject_it` | char |  | Betreff (Italienisch): Titel des Dokuments; ohne Angabe der Name. |
| `template_id` | → `atrion.document.template` | ja | Vorlage |


### atrion.document.enclosure

atrion: Beilage erstellter Dokumente. Modul `atrion_documents`, erbt `atrion.archive.mixin`, `atrion.public.id.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `edition` | char | ja | Ausgabe: Jahr oder Datum der Ausgabe, z. B. 2026. |
| `file` | binary | ja | Datei (PDF) |
| `in_use` | boolean |  | In Gebrauch: Eine freigegebene Vorlage verwendet sie: Sie ändert nicht mehr. *(berechnet)* |
| `language` | selection |  | Sprache: Nur für Texte in dieser Sprache; leer: für alle. |
| `name` | char | ja | Titel |
| `pages` | integer |  | Seiten |
| `version_ids` | ⇄ `atrion.document.template.version` |  | Freigegebene Versionen damit |


## Datenschutz

Ein Begehren einer betroffenen Person: Auskunft oder Löschung, mit Frist, Identitätsprüfung und Abschluss.

### atrion.privacy.request

atrion: Begehren einer betroffenen Person. Modul `atrion_privacy`, erbt `atrion.archive.mixin`, `atrion.public.id.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `atrion_uuid` | char |  | Öffentliche ID: UUID, mit der REST und MCP diesen Datensatz bezeichnen; sie ändert sich nie. |
| `contact_id` | → `res.partner` | ja | Person: Der Kontakt, der das Begehren stellt, eine Person oder eine Firma. |
| `date_closed` | date |  | Abgeschlossen am: Tag, an dem die Antwort versandt oder das Begehren abgelehnt wurde. |
| `date_due` | date |  | Fällig am: 30 Tage nach dem Eingang; später nur, wenn dies der Person mitgeteilt wurde. |
| `date_received` | date | ja | Eingegangen am |
| `document_id` | → `documents.document` |  | Auskunft |
| `identity_by_id` | → `res.users` |  | Identität geprüft von |
| `identity_check` | selection |  | Identität geprüft durch: Wie sichergestellt wurde, dass das Begehren von der Person stammt. |
| `identity_date` | date |  | Identität geprüft am |
| `kind` | selection | ja | Art: Was die Person verlangt: Auskunft oder die Berichtigung oder Löschung von Daten. |
| `note` | text |  | Bemerkung |
| `number` | char | ja | Nummer |
| `refusal_reason` | text |  | Grund der Ablehnung |
| `result` | text |  | Ergebnis: Was berichtigt oder gelöscht wurde und was aus welchem Grund bleibt. |
| `sent_by` | selection |  | Versandart |
| `state` | selection | ja | Status |
| `user_id` | → `res.users` | ja | Verantwortung: Erhält die fällige Aktivität. |


## Stammdaten

Alle Auswahllisten haben dieselben Felder aus `atrion.master.mixin`. Gesperrte Listen (`atrion.master.locked.mixin`) kommen mit atrion und lassen sich nicht ändern; Programme verweisen auf ihre Werte über `code`.

| Modell | Beschreibung | Pflegbar |
|---|---|---|
| `atrion.master.allocation.key` | Verteilschlüssel | nein, gesperrt |
| `atrion.master.ancillary.cost` | Nebenkostenart | nein, gesperrt |
| `atrion.master.ancillary.room.type` | Art des Nebenraums | nein, gesperrt |
| `atrion.master.bank.usage` | Verwendung des Bankkontos | nein, gesperrt |
| `atrion.master.communication.type` | Kommunikationsart | nein, gesperrt |
| `atrion.master.community.type` | Art der Gemeinschaft | nein, gesperrt |
| `atrion.master.equipment` | Ausstattung eines Objekts | nein, gesperrt |
| `atrion.master.external.number.kind` | Art der externen Nummer | nein, gesperrt |
| `atrion.master.fit.out.standard` | Ausbaustandard | nein, gesperrt |
| `atrion.master.floor` | Geschoss | nein, gesperrt |
| `atrion.master.lease.termination.reason` | Kündigungsgrund eines Vertrags | nein, gesperrt |
| `atrion.master.lease.type` | Vertragsart | nein, gesperrt |
| `atrion.master.management.scope` | Verwaltungsart | nein, gesperrt |
| `atrion.master.mandate.type` | Mandatsart | nein, gesperrt |
| `atrion.master.membership.end.reason` | Grund für das Ende der Mitgliedschaft | nein, gesperrt |
| `atrion.master.membership.role` | Rolle in der Partei | nein, gesperrt |
| `atrion.master.mortgage.type` | Art der Hypothek | nein, gesperrt |
| `atrion.master.notification.channel` | Zustellweg | nein, gesperrt |
| `atrion.master.ownership.form` | Eigentumsform | nein, gesperrt |
| `atrion.master.party.type` | Parteiart | nein, gesperrt |
| `atrion.master.property.type` | Liegenschaftsart | nein, gesperrt |
| `atrion.master.relation.end.reason` | Grund für das Ende einer Beziehung | nein, gesperrt |
| `atrion.master.relation.type` | Beziehungsart | nein, gesperrt |
| `atrion.master.rent.component` | Mietzinskomponente | nein, gesperrt |
| `atrion.master.shared.facility` | Mitbenützung | nein, gesperrt |
| `atrion.master.termination.reason` | Kündigungsgrund | nein, gesperrt |
| `atrion.master.unit.type` | Objektart | nein, gesperrt |
| `atrion.master.unit.usage` | Nutzung | nein, gesperrt |
| `atrion.master.vacancy.reason` | Leerstandsgrund | nein, gesperrt |

Gemeinsame Felder:

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `default_source` | selection |  | Vorgabe aus: Woher der Wert eines Objekts kommt, wenn er nicht übersteuert ist; ohne Vorgabe wird der Wert je Objekt erfasst. |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `sequence` | integer |  | Reihenfolge |

## Register der Schweiz

Die amtlichen Verzeichnisse aus den Modulen `l10n_ch_locality` (Postleitzahlen von swisstopo, Gemeinden und Bezirke des BFS) und `l10n_ch_bank_master` (Bankenstamm von SIX). Ein monatlicher Lauf gleicht sie mit der Quelle ab und schreibt ein Protokoll; nichts wird gelöscht, Verschwundenes wird archiviert. Kontakte verweisen über `l10n_ch_municipality_id` auf die Gemeinde, Bankkonten über `l10n_ch_bank_id` auf den Bankenstamm.

### res.city

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `l10n_ch_additional_number` | char |  | Zusatzziffer: Zwei Ziffern, die Ortschaften mit derselben Postleitzahl unterscheiden. |
| `l10n_ch_bfs_number` | integer |  | BFS-Nummer: Gemeinde mit dem grössten Anteil an den Adressen der Ortschaft. |
| `l10n_ch_changed_on` | date |  | Letzte Änderung: Datum der Aktualisierung, die zuletzt einen Wert aus der Quelle geändert hat. |
| `l10n_ch_coord_e` | float |  | Ost (LV95) |
| `l10n_ch_coord_n` | float |  | Nord (LV95) |
| `l10n_ch_language` | selection |  | Sprache |
| `l10n_ch_municipality_id` | → `l10n_ch.municipality` |  | Gemeinde |
| `l10n_ch_municipality_ids` | ⇄ `l10n_ch.municipality` |  | Alle Gemeinden: Alle Gemeinden, in die die Ortschaft reicht. |
| `l10n_ch_run_id` | → `l10n_ch.locality.run` |  | Letzte Aktualisierung |
| `l10n_ch_source` | selection |  | Quelle: swisstopo: von der monatlichen Aktualisierung nachgeführt. Manuell: wird von ihr nie archiviert. |
| `l10n_ch_valid_from` | date |  | Gültig ab |
| `l10n_ch_valid_to` | date |  | Gültig bis |
| `l10n_ch_zip6` | char |  | PLZ6: Postleitzahl und Zusatzziffer, z. B. 8000-00. |
| `l10n_ch_zip_id` | integer |  | ZIP_ID: Schlüssel der Ortschaft bei der Post und bei swisstopo; der Import gleicht darüber ab. |


### l10n_ch.municipality

Gemeinde (Schweiz). Modul `l10n_ch_locality`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `bfs_number` | integer | ja | BFS-Nummer |
| `city_ids` | ⇇ `res.city` |  | Ortschaften |
| `district_id` | → `l10n_ch.district` |  | Bezirk |
| `historical_code` | integer | ja | Historische Nummer: Schlüssel der Gemeinde im amtlichen Gemeindeverzeichnis; ändert bei jeder Mutation. |
| `mutation_number` | integer |  | Mutationsnummer: Nummer der Mutation des Bundesamts für Statistik, die diese Gemeinde beendet hat. |
| `name` | char | ja | Name |
| `predecessor_ids` | ⇇ `l10n_ch.municipality` |  | Vorgänger |
| `run_id` | → `l10n_ch.locality.run` |  | Letzte Aktualisierung |
| `short_name` | char |  | Kurzname |
| `state_id` | → `res.country.state` |  | Kanton |
| `successor_id` | → `l10n_ch.municipality` |  | Nachfolger: Gemeinde, die diese nach einer Fusion oder anderen Mutation weiterführt. |
| `valid_from` | date |  | Gültig ab |
| `valid_to` | date |  | Gültig bis |


### l10n_ch.district

Bezirk (Schweiz). Modul `l10n_ch_locality`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `bfs_number` | integer | ja | BFS-Nummer |
| `historical_code` | integer | ja | Historische Nummer: Schlüssel des Bezirks im amtlichen Gemeindeverzeichnis; ändert bei jeder Mutation. |
| `municipality_ids` | ⇇ `l10n_ch.municipality` |  | Gemeinden |
| `name` | char | ja | Name |
| `run_id` | → `l10n_ch.locality.run` |  | Letzte Aktualisierung |
| `short_name` | char |  | Kurzname |
| `state_id` | → `res.country.state` |  | Kanton |
| `valid_from` | date |  | Gültig ab |
| `valid_to` | date |  | Gültig bis |


### res.country.state

Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `l10n_ch_bfs_number` | integer |  | BFS-Kantonsnummer: Nummer des Kantons im amtlichen Gemeindeverzeichnis des Bundesamts für Statistik, z. B. 1 für Zürich. |
| `l10n_ch_canton_name` | char |  | Kantonsname: Name des Kantons in der Sprache der angemeldeten Person. Leer ausserhalb der Schweiz. *(berechnet)* |
| `l10n_ch_district_ids` | ⇇ `l10n_ch.district` |  | Bezirke |
| `l10n_ch_emblem_url` | char |  | Kantonswappen: Pfad des Wappens (SVG). Leer ausserhalb der Schweiz und solange die Wappen in den Einstellungen ausgeschaltet sind. *(berechnet)* |
| `l10n_ch_municipality_ids` | ⇇ `l10n_ch.municipality` |  | Gemeinden |


### l10n_ch.locality.run

Aktualisierung der Schweizer Ortschaften oder Gemeinden. Modul `l10n_ch_locality`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `correction_pending` | boolean |  | Adressen noch nicht korrigiert: Gesetzt, bis der Durchgang über alle Adressen fertig ist, damit die nächste Aktualisierung ihn nachholt. |
| `count_addresses` | integer |  | Andere Adressen korrigiert: Adressen anderer Datensätze als Kontakte (l10n_ch.address.mixin), etwa Liegenschaften. |
| `count_archived` | integer |  | Nicht mehr gültig |
| `count_created` | integer |  | Neu |
| `count_partners` | integer |  | Kontakte korrigiert |
| `count_reactivated` | integer |  | Wieder gültig |
| `count_read` | integer |  | Gelesen |
| `count_unchanged` | integer |  | Unverändert |
| `count_updated` | integer |  | Geändert |
| `data_date` | date |  | Datenstand |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | Datei |
| `file_size` | integer |  | Bytes |
| `finished_at` | datetime |  | Beendet |
| `message` | text |  | Meldung |
| `mutations_url` | char |  | Quelle der Mutationen |
| `register` | selection | ja | Register |
| `source_url` | char |  | Quelle |
| `started_at` | datetime | ja | Gestartet |
| `state` | selection | ja | Status |
| `trigger` | selection | ja | Auslöser |
| `unchanged_file` | boolean |  | Gleiche Datei wie letztes Mal |
| `user_id` | → `res.users` |  | Gestartet von |


### l10n_ch.bank

Eintrag im Bankenstamm (IID). Modul `l10n_ch_bank_master`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `account_count` | integer |  | Anzahl Konten *(berechnet)* |
| `account_ids` | ⇇ `res.partner.bank` |  | Bankkonten |
| `active` | boolean |  | Aktiv |
| `bic` | char |  | BIC |
| `building_number` | char |  | Hausnummer |
| `changed_on` | date |  | Geändert am |
| `city` | char |  | Ort |
| `concatenated` | boolean |  | Fusioniert |
| `country_id` | → `res.country` |  | Land |
| `eurosic` | boolean |  | euroSIC |
| `headquarters_id` | → `l10n_ch.bank` |  | Hauptsitz |
| `headquarters_iid` | integer |  | IID des Hauptsitzes |
| `iid` | integer | ja | IID: Institut-Identifikation (früher Clearing-Nummer), Stellen 5 bis 9 der IBAN. |
| `iid_code` | char |  | IID (5-stellig) |
| `iid_type` | selection |  | Art |
| `in_liquidation` | boolean |  | In Liquidation |
| `ip_chf` | boolean |  | Instant Payments CHF |
| `is_qr_iid` | boolean |  | QR-IID: IIDs 30000 bis 31999 sind QR-IIDs: QR-IBANs nur für QR-Rechnungen mit QR-Referenz. |
| `lsv_chf` | boolean |  | LSV+/BDD CHF |
| `lsv_eur` | boolean |  | LSV+/BDD EUR |
| `name` | char |  | Name |
| `qr_iid_bank_id` | → `l10n_ch.bank` |  | QR-IID von: Bei einer QR-IID: die Bank, der sie zugeteilt ist. |
| `qr_iid_bank_iid` | integer |  | QR-IID zugeteilt an IID |
| `rtgs_chf` | boolean |  | RTGS-Kundenzahlungen CHF |
| `run_id` | → `l10n_ch.bank.run` |  | Letzte Aktualisierung |
| `sic` | boolean |  | SIC |
| `sic_iid` | char |  | SIC-IID |
| `street` | char |  | Strasse |
| `successor_id` | → `l10n_ch.bank` |  | Nachfolger |
| `successor_iid` | integer |  | Nachfolge-IID |
| `valid_from` | date |  | Gültig ab |
| `valid_to` | date |  | Gültig bis |
| `zip` | char |  | PLZ |


### l10n_ch.bank.run

Aktualisierung des Bankenstamms. Modul `l10n_ch_bank_master`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `count_accounts` | integer |  | Bankkonten verknüpft |
| `count_archived` | integer |  | Nicht mehr gültig |
| `count_created` | integer |  | Neu |
| `count_merged` | integer |  | Fusioniert |
| `count_reactivated` | integer |  | Wieder gültig |
| `count_read` | integer |  | Gelesen |
| `count_unchanged` | integer |  | Unverändert |
| `count_updated` | integer |  | Geändert |
| `data_date` | date |  | Datenstand |
| `file_hash` | char |  | SHA-256 |
| `file_name` | char |  | Datei |
| `file_size` | integer |  | Bytes |
| `finished_at` | datetime |  | Beendet |
| `message` | text |  | Meldung |
| `register` | selection | ja | Register |
| `source_url` | char |  | Quelle |
| `started_at` | datetime | ja | Gestartet |
| `state` | selection | ja | Status |
| `trigger` | selection | ja | Auslöser |
| `unchanged_file` | boolean |  | Gleiche Datei wie letztes Mal |
| `user_id` | → `res.users` |  | Gestartet von |


## Schnittstelle

Die Modelle der App atrion API für Clients, Schlüssel, OAuth und Grenzen. Zur Nutzung siehe [API](../api/index.md) und [MCP](../mcp/index.md).

### atrion.api.client

atrion: API-Client. Modul `atrion_api, atrion_privacy`, erbt `atrion.history.mixin`, `atrion.privacy.recipient.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `access` | selection | ja | Zugriff: Nur lesen: nur Operationen, die nichts ändern, mit Tokens nur zum Lesen. |
| `active` | boolean |  | Aktiv |
| `all_mandates` | boolean |  | Alle Mandate: Alle Mandate, auch später angelegte (Onboarding und Betrieb). |
| `audit_history_html` | html |  | Verlauf: Die Änderungen und Ereignisse dieses Datensatzes, wie das Audit sie erfasst hat; sie erscheinen etwa eine Minute später. *(berechnet)* |
| `code` | char | ja | Kurzname: 3 bis 32 Zeichen: Kleinbuchstaben, Ziffern und Bindestriche, z. B. abacus-export. |
| `expires_at` | date | ja | Client gültig bis: Höchstens ein Jahr im Voraus. Danach wird der Client deaktiviert und seine Tokens werden gelöscht. |
| `expires_soon` | boolean |  | Läuft bald ab *(berechnet)* |
| `expiry_reminded` | boolean |  | An Ablauf erinnert |
| `mandate_count` | integer |  | Anzahl Mandate *(berechnet)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandate: Die Mandate, die der Client sehen darf. Leer: keine. |
| `oauth_client_id` | char |  | OAuth-Client-ID *(berechnet)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth-Zugang |
| `oauth_scopes` | selection | ja | OAuth-Scopes: Wofür Tokens aus client_credentials gelten. |
| `purpose` | text | ja | Zweck |
| `recipient_area` | selection |  | Gebiet statt Staat: Wenn sich der Empfänger nur auf ein Gebiet festlegt oder auf keines. |
| `recipient_country_id` | → `res.country` |  | Bearbeitung der Daten in: Der Staat, in dem der Empfänger Personendaten bearbeitet; die Auskunft an die Person nennt ihn. |
| `recipient_incomplete` | boolean |  | Staat oder Garantie fehlt *(berechnet)* |
| `recipient_safeguard` | char |  | Garantie im Ausland: Was die Daten ausserhalb der Schweiz schützt, zum Beispiel ein angemessener Datenschutz des Staats (Anhang 1 DSV) oder Standardvertragsklauseln. |
| `responsible_id` | → `res.users` | ja | API-Verantwortlich |
| `user_id` | → `res.users` | ja | Technischer Benutzer |


### atrion.oauth.client

atrion: OAuth-Client. Modul `atrion_api`, erbt `atrion.history.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv: Inaktiv: keine neuen Tokens. |
| `api_client_id` | → `atrion.api.client` |  | API-Client |
| `audit_history_html` | html |  | Verlauf: Die Änderungen und Ereignisse dieses Datensatzes, wie das Audit sie erfasst hat; sie erscheinen etwa eine Minute später. *(berechnet)* |
| `client_id` | char | ja | Client-ID |
| `client_uri` | char |  | Website |
| `confidential` | boolean |  | Mit Geheimnis: Der Client meldet sich mit einem Geheimnis an (client_secret_post oder client_secret_basic); ohne ist er ein öffentlicher Client mit PKCE. |
| `grant_count` | integer |  | Verbindungen *(berechnet)* |
| `grant_ids` | ⇇ `atrion.oauth.grant` |  | Zustimmungen |
| `has_secret` | boolean |  | Geheimnis gesetzt *(berechnet)* |
| `last_used_at` | datetime |  | Letztes Token |
| `metadata_fetched_at` | datetime |  | Metadaten geladen am |
| `name` | char | ja | Name |
| `redirect_uris` | text |  | Rückleitungsadressen: Exakte Adressen, eine pro Zeile. |
| `registration_type` | selection | ja | Herkunft |
| `scopes` | selection | ja | Scopes |
| `secret_hash` | char |  | Geheimnis (Hash) |
| `template_id` | → `atrion.oauth.client.template` |  | Vorlage: Füllt die bekannten Rückleitungsadressen des Clients aus. |


### atrion.oauth.client.template

atrion: Vorlage für OAuth-Clients. Modul `atrion_api`, erbt `atrion.history.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `audit_history_html` | html |  | Verlauf: Die Änderungen und Ereignisse dieses Datensatzes, wie das Audit sie erfasst hat; sie erscheinen etwa eine Minute später. *(berechnet)* |
| `confidential` | boolean |  | Mit Geheimnis |
| `name` | char | ja | Name |
| `note` | text |  | Bemerkung |
| `redirect_uris` | text | ja | Rückleitungsadressen: Eine Adresse pro Zeile. |
| `scopes` | selection | ja | Scopes |
| `sequence` | integer |  | Reihenfolge |


### atrion.oauth.grant

atrion: verbundene App. Modul `atrion_api`, erbt `atrion.history.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `apikey_id` | integer |  | Zugriffstoken |
| `audit_history_html` | html |  | Verlauf: Die Änderungen und Ereignisse dieses Datensatzes, wie das Audit sie erfasst hat; sie erscheinen etwa eine Minute später. *(berechnet)* |
| `client_id` | → `atrion.oauth.client` | ja | App |
| `expires_at` | datetime | ja | Gültig bis |
| `last_used_at` | datetime |  | Letzte Erneuerung |
| `previous_hashes` | json |  | Frühere Hashes |
| `refresh_token_hash` | char |  | Hash des Refresh-Tokens |
| `revoked_at` | datetime |  | Widerrufen am |
| `scopes` | char | ja | Scopes |
| `state` | selection |  | Status *(berechnet)* |
| `user_id` | → `res.users` | ja | Person |


### atrion.oauth.code

atrion: OAuth-Autorisierungscode. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `client_id` | → `atrion.oauth.client` | ja | Client |
| `code_challenge` | char | ja | Code-Challenge |
| `code_hash` | char | ja | Code-Hash |
| `duration_days` | integer | ja | Dauer in Tagen |
| `expires_at` | datetime | ja | Läuft ab am |
| `grant_id` | → `atrion.oauth.grant` |  | Zustimmung |
| `redeemed_at` | datetime |  | Eingelöst am |
| `redirect_uri` | char | ja | Rückleitungsadresse |
| `scopes` | char | ja | Scopes |
| `user_id` | → `res.users` | ja | Benutzer |


### atrion.rate.limit

atrion: Rate-Limit. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `channel` | selection | ja | Schnittstelle |
| `limit` | integer | ja | Erlaubte Anfragen |
| `name` | char | ja | Name |
| `operation_kind` | selection | ja | Anfragen |
| `subject` | selection | ja | Gezählt je |
| `user_id` | → `res.users` |  | Nur für: Nur für diese Person oder den Benutzer dieses API-Clients. Eine solche Regel ersetzt die allgemeinen Regeln für Personen und Clients. |
| `window_seconds` | integer | ja | Zeitfenster (Sekunden) |


### atrion.idempotency

atrion: Idempotenz-Schlüssel. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `headers` | json |  | Header |
| `input_hash` | char | ja | Eingabe-Hash |
| `key` | char | ja | Schlüssel |
| `operation` | char | ja | Operation |
| `response` | json |  | Antwort |
| `status_code` | integer | ja | Status |
| `user_id` | → `res.users` | ja | Benutzer |
