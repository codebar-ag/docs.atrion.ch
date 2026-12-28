---
description: "Référence de l'API atrion : Import. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

L'import d'une instance avec début et fin, et des appels groupés jusqu'à 500 opérations, par exemple pour la reprise depuis un ancien système, aussi à titre d'essai.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Recherche les exécutions d'import par filtre, texte libre et tri.](import_run_search.md)
[**import_run_current** `POST /import_runs/current` Si cette instance a déjà été remplie par un import, et par lequel.](import_run_current.md)
[**import_run_start** `POST /import_runs/start` Annonce l'import de cette instance avant son premier enregistrement.](import_run_start.md)
[**import_run_read** `GET /import_runs/{id}` Lit un import par son id, avec tous les champs que l'API affiche.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Termine l'import après son dernier enregistrement, avec le nombre d'enregistrements créés.](import_run_finish.md)
[**batch** `POST /batch` Exécuter jusqu'à 500 opérations](batch.md)
</div>
