---
description: "Strumenti MCP di atrion per Dati di base: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dati di base

Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `bank_read` | lettura | atrion User | Legge una banca dell'anagrafica bancaria tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lettura | atrion User | Cerca le banche dell'anagrafica bancaria per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `document_type_read` | lettura | atrion User | Legge un tipo di documento tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lettura | atrion User | Cerca i tipi di documento per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `house_knowledge_archive` | scrittura | atrion Administrator | Archivia un testo delle regole interne. ([REST](../../api/referenz/stammdaten/house_knowledge_archive.md)) |
| `house_knowledge_create` | scrittura | atrion Administrator | Crea un testo delle regole interne. ([REST](../../api/referenz/stammdaten/house_knowledge_create.md)) |
| `house_knowledge_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un testo delle regole interne registrato per errore: nulla vi rimanda; le risposte già date conservano la loro breve citazione. ([REST](../../api/referenz/stammdaten/house_knowledge_delete_mistake.md)) |
| `house_knowledge_read` | lettura | atrion Administrator | Legge un testo delle regole interne tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/house_knowledge_read.md)) |
| `house_knowledge_search` | lettura | atrion Administrator | Cerca i testi delle regole interne per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/house_knowledge_search.md)) |
| `house_knowledge_update` | scrittura | atrion Administrator | Modifica campi del testo delle regole interne. ([REST](../../api/referenz/stammdaten/house_knowledge_update.md)) |
| `inbox_configure` | scrittura | base.group_system | Modifica l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail. ([REST](../../api/referenz/stammdaten/inbox_configure.md)) |
| `inbox_settings` | lettura | base.group_system | Mostra l'indirizzo e-mail della posta in arrivo e di chi accetta le e-mail. ([REST](../../api/referenz/stammdaten/inbox_settings.md)) |
| `mandate_bank_account_confirm` | scrittura | account.group_validate_bank_account | Conferma come autentico un conto di un mandato, affinché Odoo registri fatture con esso: confronta prima l'IBAN con un documento della banca e indica quello confrontato. ([REST](../../api/referenz/stammdaten/mandate_bank_account_confirm.md)) |
| `mandate_bank_account_read` | lettura | atrion User | Legge un conto bancario di un mandato tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/stammdaten/mandate_bank_account_read.md)) |
| `mandate_bank_account_search` | lettura | atrion User | Cerca i conti bancari dei mandati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/mandate_bank_account_search.md)) |
| `address_check` | lettura | atrion User | Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni (Str., St.), accenti e piccoli errori di battitura, con la grafia della Posta. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lettura | atrion User | Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del suo IID, la banca i cui dati valgono (la succeditrice di una banca fusa, la titolare di un QR-IID) e un avviso per QR-IBAN e banche fuse, non valide o sconosciute. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lettura | atrion User | Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lettura | atrion User | Le due cifre su cui si basa una pigione in Svizzera, per un giorno: il tasso di riferimento in vigore e l'ultimo indice dei prezzi al consumo pubblicato. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lettura | atrion User | I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede e, per un'azienda ripresa, le aziende che le succedono. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lettura | atrion User | Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | scrittura | atrion Administrator | Archivia un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | scrittura | atrion Administrator | Crea un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lettura | atrion User | Legge un ramo o una professione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lettura | atrion User | Cerca i rami e le professioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | scrittura | atrion Administrator | Modifica campi del ramo o della professione. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `master_team_role_archive` | scrittura | atrion Administrator | Archivia un ruolo nel team. ([REST](../../api/referenz/stammdaten/master_team_role_archive.md)) |
| `master_team_role_create` | scrittura | atrion Administrator | Crea un ruolo nel team. ([REST](../../api/referenz/stammdaten/master_team_role_create.md)) |
| `master_team_role_read` | lettura | atrion User | Legge un ruolo nel team tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/stammdaten/master_team_role_read.md)) |
| `master_team_role_search` | lettura | atrion User | Cerca i ruoli nel team per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/master_team_role_search.md)) |
| `master_team_role_update` | scrittura | atrion Administrator | Modifica i campi di un ruolo nel team. ([REST](../../api/referenz/stammdaten/master_team_role_update.md)) |
| `municipality_read` | lettura | atrion User | Legge un comune tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lettura | atrion User | Cerca i comuni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `postal_code_read` | lettura | atrion User | Legge un numero postale tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lettura | atrion User | Cerca i numeri postali per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `street_read` | lettura | atrion User | Legge una via della Posta tramite l'id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lettura | atrion User | Cerca vie per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/street_search.md)) |
