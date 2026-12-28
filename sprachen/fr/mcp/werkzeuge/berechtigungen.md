---
description: "Outils MCP d'atrion pour Gérances, équipes et utilisateurs : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Gérances, équipes et utilisateurs

Gérances, équipes et quelles personnes travaillent pour quelle gérance (app Autorisations). Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `management_unit_archive` | écriture | atrion Administrator | Archive une gérance. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | écriture | atrion Administrator | Crée une gérance. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lecture | atrion User | Lit une gérance par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lecture | atrion User | Recherche les gérances par filtre, texte libre et tri. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | écriture | atrion Administrator | Modifie des champs de la gérance. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | écriture | atrion Administrator | Archive une équipe. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_attach` | écriture | atrion User | Affecte une équipe à un mandat ou à une gérance : ses membres voient le mandat, ou tous les mandats de la gérance. ([REST](../../api/referenz/berechtigungen/team_attach.md)) |
| `team_create` | écriture | atrion Administrator | Crée une équipe. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_detach` | écriture | atrion User | Détache une équipe d'un mandat ou d'une gérance : ses membres ne le voient plus, sauf si une autre équipe ou affectation le permet. ([REST](../../api/referenz/berechtigungen/team_detach.md)) |
| `team_read` | lecture | atrion User | Lit une équipe par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_restore` | écriture | atrion Administrator | Rétablit une équipe archivée : ses membres voient de nouveau les mandats auxquels elle est affectée. ([REST](../../api/referenz/berechtigungen/team_restore.md)) |
| `team_search` | lecture | atrion User | Recherche les équipes par filtre, texte libre et tri. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | écriture | atrion Administrator | Modifie des champs de l'équipe. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `team_member_create` | écriture | atrion Administrator | Ajoute un membre à une équipe. ([REST](../../api/referenz/berechtigungen/team_member_create.md)) |
| `team_member_read` | lecture | atrion User | Lit un membre d'une équipe par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/berechtigungen/team_member_read.md)) |
| `team_member_remove` | écriture | atrion Administrator | Retire une personne d'une équipe : l'accès aux mandats de l'équipe prend fin aussitôt, sauf si une autre équipe le donne. ([REST](../../api/referenz/berechtigungen/team_member_remove.md)) |
| `team_member_search` | lecture | atrion User | Recherche les membres des équipes par filtre, texte libre et tri. ([REST](../../api/referenz/berechtigungen/team_member_search.md)) |
| `team_member_update` | écriture | atrion Administrator | Modifie des champs d'un membre d'une équipe. ([REST](../../api/referenz/berechtigungen/team_member_update.md)) |
| `atrion_user_read` | lecture | atrion Administrator | Lit un utilisateur par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lecture | atrion Administrator | Recherche les utilisateurs atrion par filtre, texte libre et tri. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
