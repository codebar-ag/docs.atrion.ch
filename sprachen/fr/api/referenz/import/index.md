---
description: "Référence de l'API atrion : Import. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Imports pour la reprise depuis un ancien système et appels groupés.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Recherche les exécutions d'import par filtre, texte libre et tri.](import_run_search.md)
[**import_run_read** `GET /import_runs/{id}` Lit une exécution d'import par son id, avec tous les champs que l'API affiche.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Termine une exécution d'import en cours et enregistre son rapport : nombres par type de données, aucune donnée personnelle.](import_run_finish.md)
[**import_run_revert** `POST /import_runs/{id}/revert` Supprime les enregistrements créés par une exécution d'import (affiliations, mandats avec leur société, parties, paramètres, communications, comptes bancaires, adresses, contacts), dans l'ordre inverse du chargement.](import_run_revert.md)
[**import_run_start** `POST /op/import_run.start` Démarre une exécution de l'importateur atrion et renvoie son id.](import_run_start.md)
[**batch** `POST /batch` Exécuter jusqu'à 500 opérations](batch.md)
[**data_go_live** `POST /op/data.go_live` Termine la reprise des anciennes données : une seule fois et de manière irréversible.](data_go_live.md)
[**data_reset** `POST /op/data.reset` Supprime toutes les données métier d'atrion avant la mise en service : affiliations, mandats avec leur société, parties, contacts avec adresses, communications et comptes bancaires, ainsi que les gérances et branches apportées par l'import.](data_reset.md)
[**data_status** `POST /op/data.status` Indique si atrion est en service (data.go_live effectué) et depuis quand ; avant, les données peuvent être réinitialisées.](data_status.md)
</div>
