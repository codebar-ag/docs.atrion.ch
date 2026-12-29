---
description: "Référence de l'API atrion : Qualité des données. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Qualité des données

Exécuter les contrôles des données et lire, reprendre ou écarter leurs constats.

<div class="atrion-karten" markdown>
[**quality_check_search** `GET /quality_checks` Recherche les contrôles des données par filtre, texte libre et tri.](quality_check_search.md)
[**quality_check_read** `GET /quality_checks/{id}` Lit un contrôle des données par son id, avec tous les champs que l'API affiche.](quality_check_read.md)
[**quality_check_update** `PATCH /quality_checks/{id}` Modifie des champs du contrôle des données.](quality_check_update.md)
[**quality_check_run** `POST /quality_checks/{id}/run` Exécute un contrôle des données, même désactivé.](quality_check_run.md)
[**quality_finding_search** `GET /quality_findings` Recherche les constats par filtre, texte libre et tri.](quality_finding_search.md)
[**quality_finding_read** `GET /quality_findings/{id}` Lit un constat d'un contrôle des données par son id, avec tous les champs que l'API affiche.](quality_finding_read.md)
[**quality_finding_apply** `POST /quality_findings/{id}/apply` Reprend la proposition d'un constat dont le next_step est apply, par l'opération qu'une personne utiliserait (p. ex. contact.update), et clôt le constat.](quality_finding_apply.md)
[**quality_finding_ignore** `POST /quality_findings/{id}/ignore` Écarte un constat actif : il reste hors de la liste ouverte tant qu'une exécution le trouve avec les mêmes faits.](quality_finding_ignore.md)
[**quality_finding_reopen** `POST /quality_findings/{id}/reopen` Rend de nouveau actif un constat écarté.](quality_finding_reopen.md)
</div>
