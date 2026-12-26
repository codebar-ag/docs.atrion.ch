---
description: "atrion API contact_create (POST /contacts): Crea un contatto."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_create

`POST /api/atrion/v1/contacts`

Crea un contatto. Con dry_run verifica soltanto e restituisce tutti gli errori.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_create` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `contact.create` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `communications` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `bank_accounts` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `allow_duplicate` | boolean |  | Creare anche se esiste un possibile duplicato (altrimenti 409 possible-duplicate con i candidati). |
| `name` | string |  | Nome completo; per le persone composto da nome e cognome se omesso. |
| `is_company` | boolean |  | True per un'azienda, false per una persona. |
| `company` | Valore: id o codice |  | Azienda di cui questa persona è la persona di contatto. |
| `search_key` | string |  | Nome breve per trovare rapidamente il contatto. |
| `first_name` | string |  | Nome |
| `last_name` | string |  | Cognome |
| `name_addition` | string |  | Riga supplementare nel blocco indirizzo. |
| `nickname` | string |  | Nome con cui la persona è chiamata (eCH-0011 callName). |
| `academic_title` | string |  | Per esempio Dr. o Prof. |
| `industry` | Valore: id o codice |  | Settore o professione: id o codice di res.partner.industry (dati di base). |
| `gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso |
| `date_of_birth` | date |  | Data di nascita |
| `date_of_death` | date |  | Data di decesso |
| `nationality` | Valore: id o codice |  | Nazionalità: id o codice ISO 3166 del paese, p. es. CH. |
| `place_of_origin` | string |  | Per i cittadini svizzeri; più luoghi separati da virgola, il cantone di attinenza si riferisce al primo. |
| `canton_of_origin` | Valore: id o codice |  | Cantone di attinenza |
| `marital_status` | Valore: id o codice (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | Stato civile |
| `occupation` | string |  | Posizione lavorativa |
| `employer` | string |  | Datore di lavoro |
| `residence_permit` | Valore: id o codice (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Permesso per stranieri |
| `residence_permit_until` | date |  | Permesso per stranieri valido fino al |
| `legal_form` | Valore: id o codice (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Forma giuridica |
| `business_uid` | string |  | Numero d'identificazione delle imprese (IDI), CHE-123.456.789. Conservato nell'identificativo CH_EN. |
| `vat_number` | string |  | È possibile utilizzare '/' per indicare che il cliente non possiede un codice fiscale. |
| `commercial_register` | string |  | Ad esempio CH-020.3.012.345-6. |
| `lang` | string: `en_GB`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `notification_channel` | Valore: id o codice (`post`, `email`, `portal`) |  | Come lettere e comunicazioni raggiungono il contatto. |
| `tags` | Elenco di Valore: id o codice |  | Etichette |
| `note` | string |  | Note |
| `email` | string |  | Indirizzo e-mail principale, salvato in minuscolo; gli altri in communications. |
| `phone` | string |  | Numero di telefono principale, salvato in E.164 (secondo il paese del contatto); gli altri in communications. |
| `website` | string |  | Sito web principale; gli altri in communications. |
| `street` | string |  | Nome via |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `street2` | string |  | Indirizzo 2 |
| `zip` | string |  | NPA |
| `city` | string |  | Località |
| `canton` | Valore: id o codice |  | Stato |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `care_of` | string |  | c/o |
| `po_box` | string |  | Numero della casella postale. |
| `address_block_manual` | boolean |  | Mantenere il blocco indirizzo come inserito; non viene più generato. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Fonte d'importazione |
| `import_internal_key` | string |  | Chiave d'importazione interna |
| `import_reference` | string |  | Numero precedente |
