---
description: "Référence de l'API atrion : Gérances, équipes et utilisateurs. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Gérances, équipes et utilisateurs

Gérances, équipes et quelles personnes travaillent pour quelle gérance (app Autorisations).

<div class="atrion-karten" markdown>
[**management_unit_search** `GET /management_units` Recherche les gérances par filtre, texte libre et tri.](management_unit_search.md)
[**management_unit_create** `POST /management_units` Crée une gérance.](management_unit_create.md)
[**management_unit_read** `GET /management_units/{id}` Lit une gérance par son id, avec tous les champs que l'API affiche.](management_unit_read.md)
[**management_unit_update** `PATCH /management_units/{id}` Modifie des champs de la gérance.](management_unit_update.md)
[**management_unit_archive** `POST /management_units/{id}/archive` Archive une gérance.](management_unit_archive.md)
[**team_search** `GET /teams` Recherche les équipes par filtre, texte libre et tri.](team_search.md)
[**team_create** `POST /teams` Crée une équipe.](team_create.md)
[**team_read** `GET /teams/{id}` Lit une équipe par son id, avec tous les champs que l'API affiche.](team_read.md)
[**team_update** `PATCH /teams/{id}` Modifie des champs de l'équipe.](team_update.md)
[**team_archive** `POST /teams/{id}/archive` Archive une équipe.](team_archive.md)
[**team_attach** `POST /teams/{id}/attach` Affecte une équipe à un mandat ou à une gérance : ses membres voient le mandat, ou tous les mandats de la gérance.](team_attach.md)
[**team_detach** `POST /teams/{id}/detach` Détache une équipe d'un mandat ou d'une gérance : ses membres ne le voient plus, sauf si une autre équipe ou affectation le permet.](team_detach.md)
[**team_restore** `POST /teams/{id}/restore` Rétablit une équipe archivée : ses membres voient de nouveau les mandats auxquels elle est affectée.](team_restore.md)
[**team_member_search** `GET /team_members` Recherche les membres des équipes par filtre, texte libre et tri.](team_member_search.md)
[**team_member_create** `POST /team_members` Ajoute un membre à une équipe.](team_member_create.md)
[**team_member_read** `GET /team_members/{id}` Lit un membre d'une équipe par son id, avec tous les champs que l'API affiche.](team_member_read.md)
[**team_member_update** `PATCH /team_members/{id}` Modifie des champs d'un membre d'une équipe.](team_member_update.md)
[**team_member_remove** `POST /team_members/{id}/remove` Retire une personne d'une équipe : l'accès aux mandats de l'équipe prend fin aussitôt, sauf si une autre équipe le donne.](team_member_remove.md)
[**atrion_user_search** `GET /atrion_users` Recherche les utilisateurs atrion par filtre, texte libre et tri.](atrion_user_search.md)
[**atrion_user_read** `GET /atrion_users/{id}` Lit un utilisateur par son id, avec tous les champs que l'API affiche.](atrion_user_read.md)
</div>
