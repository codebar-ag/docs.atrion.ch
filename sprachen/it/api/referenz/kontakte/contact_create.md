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
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `academic_title` | string |  | Per esempio Dr. o Prof. |
| `address_block_manual` | boolean |  | Mantenere il blocco indirizzo come inserito; non viene più generato. |
| `allow_duplicate` | boolean |  | Creare anche se esiste un possibile duplicato (altrimenti 409 possible-duplicate con i candidati). |
| `bank_accounts` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `business_uid` | string |  | Numero d'identificazione delle imprese (IDI), CHE-123.456.789. Conservato nell'identificativo CH_EN. |
| `canton` | Valore: id o codice |  | Stato |
| `canton_of_origin` | Valore: id o codice |  | Cantone di attinenza |
| `care_of` | string |  | c/o |
| `city` | string |  | Località |
| `commercial_register` | string |  | Ad esempio CH-020.3.012.345-6. |
| `communications` | Elenco di object |  | L'elenco completo: le voci con id vengono modificate, quelle senza id aggiunte, quelle mancanti archiviate. |
| `company` | Valore: id o codice |  | Azienda di cui questa persona è la persona di contatto. |
| `country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `date_of_birth` | date |  | Data di nascita |
| `date_of_death` | date |  | Data di decesso |
| `email` | string |  | Indirizzo e-mail principale, salvato in minuscolo; gli altri in communications. |
| `employer` | string |  | Datore di lavoro |
| `first_name` | string |  | Nome |
| `gender` | Valore: id o codice (`male`, `female`, `other`) |  | Sesso |
| `house_number` | string |  | Civico |
| `house_number_suffix` | string |  | Per esempio a in 12a. |
| `import_internal_key` | string |  | Chiave d'importazione interna |
| `import_reference` | string |  | Numero precedente |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Fonte d'importazione |
| `industry` | Valore: id o codice |  | Settore o professione: id o codice di res.partner.industry (dati di base). |
| `is_company` | boolean |  | True per un'azienda, false per una persona. |
| `lang` | string: `en_GB`, `en_US`, `fr_CH`, `de_CH`, `it_IT` |  | Lingua di corrispondenza. |
| `last_name` | string |  | Cognome |
| `legal_form` | Valore: id o codice (`sole_proprietorship`, `partnership`, `limited_partnership`, `partnership_limited_by_shares`, `ag`, `gmbh`, `cooperative`, `association`, `foundation`, `foreign_branch`, `special_form`, `collective_investment_partnership`, `sicav`, `sicaf`, `public_institution`, `non_commercial_procuration`, `family_community_head`, `swiss_branch`, `federal_administration`, `cantonal_administration`, `district_administration`, `municipal_administration`, `public_body`, `federal_enterprise`, `cantonal_enterprise`, `district_enterprise`, `municipal_enterprise`, `public_corporation_enterprise`, `simple_partnership`, `foreign_branch_unregistered`, `foreign_public_enterprise`, `foreign_public_administration`, `international_organisation`, `other_cooperative`, `trust`, `fund`, `foreign_enterprise`, `other`) |  | Forma giuridica |
| `marital_status` | Valore: id o codice (`single`, `married`, `widowed`, `divorced`, `unmarried`, `registered_partnership`, `dissolved_partnership`, `unknown`) |  | Stato civile |
| `name` | string |  | Nome completo; per le persone composto da nome e cognome se omesso. |
| `name_addition` | string |  | Riga supplementare nel blocco indirizzo. |
| `nationality` | Valore: id o codice |  | Nazionalità: id o codice ISO 3166 del paese, p. es. CH. |
| `nickname` | string |  | Nome con cui la persona è chiamata (eCH-0011 callName). |
| `note` | string |  | Note |
| `notification_channel` | Valore: id o codice (`post`, `email`, `portal`) |  | Come lettere e comunicazioni raggiungono il contatto. |
| `occupation` | string |  | Posizione lavorativa |
| `phone` | string |  | Numero di telefono principale, salvato in E.164 (secondo il paese del contatto); gli altri in communications. |
| `place_of_origin` | string |  | Per i cittadini svizzeri; più luoghi separati da virgola, il cantone di attinenza si riferisce al primo. |
| `po_box` | string |  | Numero della casella postale. |
| `po_box_only` | boolean |  | True per una casella postale senza numero: nella lettera c'è solo «Casella postale». Con un numero in po_box conta quello. |
| `residence_permit` | Valore: id o codice (`b`, `c`, `ci`, `f`, `g`, `l`, `n`, `s`, `notifiable`, `diplomat`, `international_official`, `unassigned`) |  | Permesso per stranieri |
| `residence_permit_agreement` | string: `eu_efta`, `other` |  | Sottocategoria secondo eCH-0006; vuota se non è nota. |
| `residence_permit_until` | date |  | Permesso per stranieri valido fino al |
| `search_key` | string |  | Nome breve per trovare rapidamente il contatto. |
| `street` | string |  | Nome via |
| `street2` | string |  | Indirizzo 2 |
| `tags` | Elenco di Valore: id o codice |  | Etichette |
| `vat_number` | string |  | È possibile utilizzare '/' per indicare che il cliente non possiede un codice fiscale. |
| `website` | string |  | Sito web principale; gli altri in communications. |
| `zip` | string |  | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
