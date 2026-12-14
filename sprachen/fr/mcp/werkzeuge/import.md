---
description: "Outils MCP d'atrion pour Import : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Imports pour la reprise depuis un ancien système et appels groupés. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `import_run_finish` | écriture | atrion User | Termine une exécution d'import en cours et enregistre son rapport : nombres par type de données, aucune donnée personnelle. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lecture | atrion User | Lit une exécution d'import par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | écriture | atrion Administrator | Supprime les enregistrements créés par une exécution d'import (affiliations, mandats avec leur société, parties, paramètres, communications, comptes bancaires, adresses, contacts), dans l'ordre inverse du chargement. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | lecture | atrion User | Recherche les exécutions d'import par filtre, texte libre et tri. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | écriture | atrion User | Démarre une exécution de l'importateur atrion et renvoie son id. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | écriture | atrion Administrator | Termine la reprise des anciennes données : une seule fois et de manière irréversible. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | écriture | atrion Administrator | Supprime toutes les données métier d'atrion avant la mise en service : affiliations, mandats avec leur société, parties, contacts avec adresses, communications et comptes bancaires, ainsi que les gérances et branches apportées par l'import. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | lecture | atrion User | Indique si atrion est en service (data.go_live effectué) et depuis quand ; avant, les données peuvent être réinitialisées. ([REST](../../api/referenz/import/data_status.md)) |
