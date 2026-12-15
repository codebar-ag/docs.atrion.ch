---
description: "Das Datenmodell von atrion: Mandate, Parteien, Kontakte, Stammdaten und Schnittstelle mit allen Feldern, erzeugt aus dem Code."
---

<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->

# Datenmodell

Die Modelle, die atrion zu Odoo hinzufügt, mit allen eigenen Feldern. Felder von Odoo selbst stehen nicht hier. Wie atrion auf Odoo aufbaut, steht unter [atrion und Odoo](aufbau.md).

## Überblick

Die wichtigsten Verweise (`many2one`). Mandat ist `atrion.mandate`, Partei `atrion.party`, Mitgliedschaft `atrion.party.membership`, Kontakt `res.partner`, Firma `res.company`, Verwaltung `atrion.management.unit`. Ein Mandat hat als Rechtsträger entweder einen Kontakt oder eine Partei.

```mermaid
erDiagram
    Mandat }o--|| Firma : "eigene Firma"
    Mandat }o--|| Verwaltung : "Verwaltung"
    Mandat }o--o| Kontakt : "Rechtsträger"
    Mandat }o--o| Partei : "Rechtsträger"
    Partei }o--|| Kontakt : "Adresse"
    Mitgliedschaft }o--|| Partei : "Partei"
    Mitgliedschaft }o--|| Kontakt : "Mitglied"
    Kommunikation }o--|| Kontakt : "Kontakt"
    Verwaltung }o--|| Firma : "Verwaltungsfirma"
    Mandat }o--o| Team : "Team"
```

**Importschlüssel.** Jedes fachliche Modell erbt `atrion.import.mixin` mit `import_source`, `import_internal_key`, `import_reference`, `import_date` und `import_run_id`. Bei `res.partner` und `res.partner.bank` heissen sie `atrion_import_…`. Die Tabellen unten lassen sie weg.

## Mandate

Ein Mandat ist eine verwaltete Liegenschaft. Jedes Mandat hat seine eigene Odoo-Firma (`res.company`) für die Buchhaltung.

### atrion.mandate

atrion: Mandat. Modul `atrion, atrion_api, atrion_permissions`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `company_id` | → `res.company` | ja | Firma |
| `date_end` | date |  | Ende der Verwaltung |
| `date_start` | date | ja | Beginn der Verwaltung |
| `lang` | selection | ja | Sprache |
| `legal_owner_contact_id` | → `res.partner` |  | Rechtsträger (Kontakt) |
| `legal_owner_membership_ids` | ⇇ `atrion.party.membership` |  | Mitglieder der Partei *(berechnet)* |
| `legal_owner_partner_id` | → `res.partner` |  | Anschrift Rechtsträger: Der Kontakt selbst oder die Anschrift der Partei; sie ist die Adresse der Company. |
| `legal_owner_party_id` | → `atrion.party` |  | Rechtsträger (Partei) |
| `legal_owner_type` | selection | ja | Rechtsträger ist |
| `management_company_id` | → `res.company` | ja | Verwaltet durch |
| `management_scope_id` | → `atrion.master.management.scope` | ja | Verwaltungsart |
| `management_unit_id` | → `atrion.management.unit` | ja | Verwaltung |
| `mandate_type_id` | → `atrion.master.mandate.type` | ja | Mandatsart |
| `number` | char | ja | Nummer |
| `opened_at` | datetime |  | Eröffnet am |
| `opened_by_id` | → `res.users` |  | Eröffnet von |
| `opened_channel` | selection |  | Eröffnet über |
| `retention_years` | integer | ja | Aufbewahrung (Jahre): Mindestens 10 Jahre (OR Art. 958f). |
| `state_code` | char |  | Statuscode: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `state_id` | → `atrion.master.mandate.state` | ja | Status |
| `team_id` | → `atrion.team` |  | Team: Das Team, das dieses Mandat betreut. |
| `termination_date` | date |  | Gekündigt am |
| `termination_reason_id` | → `atrion.master.termination.reason` |  | Kündigungsgrund |
| `vat_option` | boolean |  | MWST-Option |


## Parteien und Mitgliedschaften

Eine Partei ist eine Person, eine Firma oder eine Gemeinschaft (etwa eine Erbengemeinschaft). Ihre Mitglieder sind Kontakte mit Rolle, Anteil und Zeitraum.

### atrion.party

atrion: Partei. Modul `atrion`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `community_type_id` | → `atrion.master.community.type` |  | Art der Gemeinschaft |
| `member_ids` | ⇄ `res.partner` |  | Aktuelle Mitglieder *(berechnet)* |
| `membership_ids` | ⇇ `atrion.party.membership` |  | Mitgliedschaften |
| `number` | char |  | Nummer: Wird beim Erfassen aus der Nummernfolge atrion.party.number vergeben. |
| `partner_id` | → `res.partner` | ja | Adresse: Briefe und Rechnungen gehen an diesen Kontakt. Bei einer Person oder Firma ist es der Kontakt selbst. |
| `party_letter_salutation` | char |  | Briefanrede der Partei *(berechnet)* |
| `party_salutation` | char |  | Anrede der Partei *(berechnet)* |
| `party_type_code` | char |  | Artcode: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `party_type_id` | → `atrion.master.party.type` | ja | Art |


### atrion.party.membership

atrion: Mitgliedschaft. Modul `atrion`, erbt `atrion.api.mixin`, `atrion.import.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `contact_id` | → `res.partner` | ja | Mitglied |
| `correction_note` | text |  | Korrekturvermerk |
| `date_end` | date |  | Mitglied bis |
| `date_start` | date | ja | Mitglied ab |
| `end_reason_id` | → `atrion.master.membership.end.reason` |  | Grund des Endes |
| `is_current` | boolean |  | Aktuell *(berechnet)* |
| `party_id` | → `atrion.party` | ja | Partei |
| `role_id` | → `atrion.master.membership.role` | ja | Rolle |
| `share` | float |  | Anteil: Bruchteil zwischen 0 und 1, zum Beispiel eine Miteigentumsquote. |


## Kontakte

Kontakte sind Odoos `res.partner`. atrion fügt Felder mit dem Präfix `atrion_` hinzu und führt Kommunikationswege in einem eigenen Modell.

### res.partner

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_communication_ids` | ⇇ `atrion.communication` |  | Kommunikation |
| `atrion_is_party_address` | boolean |  | Anschrift einer Gemeinschaft: Die Anschrift einer Gemeinschaft; sie ist nie selbst Mitglied. |
| `atrion_managed` | boolean |  | atrion-Kontakt: Von atrion gesetzt, sobald atrion den Kontakt verwendet. atrion-Ansichten, REST und MCP zeigen nur diese. |
| `atrion_membership_ids` | ⇇ `atrion.party.membership` |  | Mitgliedschaften in Parteien |
| `atrion_merged_ids` | ⇇ `atrion.merged.contact` |  | Zusammengeführte Kontakte: In diesen Kontakt zusammengeführte Dubletten, mit den Importkennungen, an denen ein späterer Importlauf ihn erkennt. |
| `atrion_name_key` | char |  | Name für die Dublettensuche |
| `atrion_notification_channel_id` | → `atrion.master.notification.channel` |  | Zustellweg: Wie Briefe und Mitteilungen den Kontakt erreichen. |
| `atrion_party_id` | → `atrion.party` |  | Partei dieser Anschrift *(berechnet)* |
| `atrion_search_key` | char |  | Suchbegriff: Kurzname, um den Kontakt schnell zu finden. |
| `company_type` | selection |  | Kontaktart: Wechselt zwischen Person und Firma; dasselbe wie «Ist ein Unternehmen». *(berechnet)* |
| `industry_id` | → `res.partner.industry` |  | Branche/Beruf: Branche einer Firma oder Beruf einer Person; gepflegt in den Stammdaten. |
| `is_company` | boolean |  | Ist ein Unternehmen: Markieren, falls der Kontakt ein Unternehmen ist, andernfalls ist es eine Person |
| `l10n_ch_academic_title` | char |  | Titel: Zum Beispiel Dr. oder Prof. |
| `l10n_ch_address_block` | text |  | Adressblock: Empfängerblock nach den Regeln der Schweizerischen Post. |
| `l10n_ch_address_block_manual` | boolean |  | Adressblock von Hand: Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
| `l10n_ch_address_block_warning` | char |  | Warnung zum Adressblock *(berechnet)* |
| `l10n_ch_address_type_id` | → `l10n_ch.address.type` |  | Adressart: Wird in Odoos eigenem Feld Art gespeichert, das Odoo für Rechnungs- und Lieferadressen verwendet. *(berechnet)* |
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
| `type` | selection |  | Adresstyp |


### atrion.communication

atrion: Kommunikation. Modul `atrion`, erbt `atrion.import.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `communication_type_code` | char |  | Artcode: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. *(berechnet)* |
| `communication_type_id` | → `atrion.master.communication.type` | ja | Art |
| `is_default` | boolean |  | Standard: Standard dieser Art; Telefon und E-Mail gehen in den Kontakt. |
| `note` | char |  | Bemerkung: Zum Beispiel: nur abends. |
| `partner_id` | → `res.partner` | ja | Kontakt |
| `sequence` | integer |  | Reihenfolge |
| `value` | char | ja | Wert |


### res.partner.bank

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_date_end` | date |  | Gültig bis |
| `atrion_date_start` | date |  | Gültig ab |
| `atrion_holder_address` | char |  | Adresse Kontoinhaber:in: Adresse einer abweichenden Kontoinhaberin. |
| `atrion_note` | char |  | Bemerkung |
| `atrion_usage_id` | → `atrion.master.bank.usage` |  | Verwendung |


## Organisation

Die Verwaltungsfirma ist die eine `res.company` mit `atrion_is_management_company`. Verwaltungen teilen sie in Einheiten. Teams (App Berechtigungen) betreuen Mandate.

### res.company

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_is_management_company` | boolean |  | Verwaltungsfirma: Die Verwaltung selbst, im Unterschied zu den Unternehmen ihrer Mandate. |
| `atrion_mandate_id` | → `atrion.mandate` |  | Mandat: Gesetzt bei der Company eines Mandats. |


### atrion.management.unit

atrion: Verwaltung. Modul `atrion, atrion_permissions`, erbt `atrion.master.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `management_company_id` | → `res.company` | ja | Verwaltungsfirma |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `partner_id` | → `res.partner` |  | Adresse: Adresse und Absender der Briefe dieser Verwaltung. |
| `sequence` | integer |  | Reihenfolge |
| `team_ids` | ⇄ `atrion.team` |  | Teams: Die Teams, die für diese Verwaltung arbeiten. |
| `user_ids` | ⇄ `res.users` |  | Benutzer: atrion User, die die Mandate dieser Verwaltung sehen. |


### atrion.team

atrion: Team. Modul `atrion_permissions`, erbt `atrion.import.mixin`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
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

Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `atrion_management_unit_ids` | ⇄ `atrion.management.unit` |  | Verwaltungen: Ein atrion User sieht nur die Mandate dieser Verwaltungen. |
| `atrion_team_ids` | ⇄ `atrion.team` |  | Teams: Die Teams, in denen der Benutzer Mitglied ist. |


## Import

Ein Importlauf fasst alle Schreibvorgänge einer Übernahme aus einem Vorsystem zusammen und lässt sich rückgängig machen.

### atrion.import.run

atrion: Importlauf. Modul `atrion, atrion_permissions`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `date_end` | datetime |  | Beendet |
| `date_start` | datetime | ja | Gestartet |
| `kind` | selection | ja | Art |
| `report` | json |  | Bericht: Mengen je Datenart; keine Werte von Datensätzen. |
| `source` | selection | ja | Importquelle |
| `state` | selection | ja | Status |
| `user_id` | → `res.users` | ja | Gestartet von |


## Stammdaten

Alle Auswahllisten haben dieselben Felder aus `atrion.master.mixin`. Gesperrte Listen (`atrion.master.locked.mixin`) kommen mit atrion und lassen sich nicht ändern; Programme verweisen auf ihre Werte über `code`.

| Modell | Beschreibung | Pflegbar |
|---|---|---|
| `atrion.master.bank.usage` | Verwendung des Bankkontos | nein, gesperrt |
| `atrion.master.communication.type` | Kommunikationsart | nein, gesperrt |
| `atrion.master.community.type` | Art der Gemeinschaft | nein, gesperrt |
| `atrion.master.management.scope` | Verwaltungsart | nein, gesperrt |
| `atrion.master.mandate.state` | Mandatsstatus | nein, gesperrt |
| `atrion.master.mandate.type` | Mandatsart | nein, gesperrt |
| `atrion.master.membership.end.reason` | Grund für das Ende der Mitgliedschaft | nein, gesperrt |
| `atrion.master.membership.role` | Rolle in der Partei | nein, gesperrt |
| `atrion.master.notification.channel` | Zustellweg | nein, gesperrt |
| `atrion.master.party.type` | Parteiart | nein, gesperrt |
| `atrion.master.termination.reason` | Kündigungsgrund | nein, gesperrt |

Gemeinsame Felder:

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv |
| `code` | char | ja | Code: Fester technischer Schlüssel; REST, MCP und der Importer verweisen damit auf den Wert. |
| `locked` | boolean |  | Gesperrt: Mit atrion ausgeliefert und schreibgeschützt: atrion stützt sich auf die Codes. *(berechnet)* |
| `name` | char | ja | Name |
| `name_translations` | html |  | Übersetzungen: Der Name in jeder aktiven Sprache. *(berechnet)* |
| `sequence` | integer |  | Reihenfolge |

## Schnittstelle

Die Modelle der App atrion API für Clients, Schlüssel, OAuth und Grenzen. Zur Nutzung siehe [API](../api/index.md) und [MCP](../mcp/index.md).

### atrion.api.client

atrion: API-Client. Modul `atrion_api`, erbt `mail.activity.mixin`, `mail.thread`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `access` | selection | ja | Zugriff: Nur lesen: nur Operationen, die nichts ändern, mit Nur-Lese-Schlüsseln. |
| `active` | boolean |  | Aktiv |
| `all_mandates` | boolean |  | Alle Mandate: Alle Mandate, auch später angelegte (Onboarding und Betrieb). |
| `code` | char | ja | Kurzname: 3 bis 32 Zeichen: Kleinbuchstaben, Ziffern und Bindestriche, z. B. abacus-export. |
| `expires_at` | date | ja | Client gültig bis: Höchstens ein Jahr im Voraus. Danach wird der Client deaktiviert und seine Schlüssel werden gelöscht. |
| `expires_soon` | boolean |  | Läuft bald ab *(berechnet)* |
| `expiry_reminded` | boolean |  | An Ablauf erinnert |
| `key_count` | integer |  | Aktive Schlüssel *(berechnet)* |
| `key_ids` | ⇇ `atrion.api.client.key` |  | Schlüssel |
| `mandate_count` | integer |  | Anzahl Mandate *(berechnet)* |
| `mandate_ids` | ⇄ `atrion.mandate` |  | Mandate: Die Mandate, die der Client sehen darf. Leer: keine. |
| `oauth_client_id` | char |  | OAuth-Client-ID *(berechnet)* |
| `oauth_client_ids` | ⇇ `atrion.oauth.client` |  | OAuth-Zugang |
| `oauth_scopes` | selection | ja | OAuth-Scopes: Wofür Tokens aus client_credentials gelten. |
| `purpose` | text | ja | Zweck |
| `responsible_id` | → `res.users` | ja | API-Verantwortlich |
| `user_id` | → `res.users` | ja | Technischer Benutzer |


### atrion.api.client.key

atrion: Schlüssel eines API-Clients. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `client_id` | → `atrion.api.client` |  | API-Client |
| `expiration_date` | datetime |  | Gültig bis |
| `name` | char |  | Name |
| `scope` | char |  | Bereich |


### atrion.oauth.client

atrion: OAuth-Client. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `active` | boolean |  | Aktiv: Inaktiv: keine neuen Tokens. |
| `api_client_id` | → `atrion.api.client` |  | API-Client |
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

atrion: Vorlage für OAuth-Clients. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `confidential` | boolean |  | Mit Geheimnis |
| `name` | char | ja | Name |
| `note` | text |  | Hinweis |
| `redirect_uris` | text | ja | Rückleitungsadressen: Eine Adresse pro Zeile. |
| `scopes` | selection | ja | Scopes |
| `sequence` | integer |  | Reihenfolge |


### atrion.oauth.grant

atrion: verbundene App. Modul `atrion_api`.

| Feld | Typ | Pflicht | Bedeutung |
|---|---|---|---|
| `apikey_id` | integer |  | Zugriffstoken |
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
