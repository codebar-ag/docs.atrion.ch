---
description: "Strumenti MCP di atrion per Dati di base: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dati di base

Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `master_data_lists` | lettura | atrion User | Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | scrittura | atrion Administrator | Archivia un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | scrittura | atrion Administrator | Crea un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lettura | atrion User | Legge un ramo o una professione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lettura | atrion User | Cerca i rami e le professioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | scrittura | atrion Administrator | Modifica campi del ramo o della professione. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
