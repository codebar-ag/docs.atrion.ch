---
description: "Outils MCP d'atrion pour Données de base : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Données de base

Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `master_data_lists` | lecture | atrion User | Returns every master data list of atrion at once: per list its values with id, code, labels in German, French, Italian and English, position and active flag. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | écriture | atrion Administrator | Archives a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | écriture | atrion Administrator | Creates a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lecture | atrion User | Reads one industry or occupation by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lecture | atrion User | Searches master industries by filter, free text and sort. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | écriture | atrion Administrator | Changes fields of a industry or occupation. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
