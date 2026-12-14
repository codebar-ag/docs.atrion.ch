---
description: "Strumenti MCP di atrion per Dati di base: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dati di base

Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `master_data_lists` | lettura | atrion User | Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | scrittura | atrion Administrator | Archives a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | scrittura | atrion Administrator | Creates a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lettura | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lettura | atrion User | Searches master industries by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | scrittura | atrion Administrator | Changes fields of a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
