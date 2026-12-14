---
description: "Outils MCP d'atrion pour Données de base : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Données de base

Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `master_data_lists` | lecture | atrion User | Renvoie toutes les listes de données de base d'atrion en une fois : par liste, ses valeurs avec id, code, libellés en allemand, français, italien et anglais, position et indicateur actif. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | écriture | atrion Administrator | Archive une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | écriture | atrion Administrator | Crée une branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lecture | atrion User | Lit une branche ou profession par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lecture | atrion User | Recherche les branches et professions par filtre, texte libre et tri. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | écriture | atrion Administrator | Modifie des champs de la branche ou profession. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
