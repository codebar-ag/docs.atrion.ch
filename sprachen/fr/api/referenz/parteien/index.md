---
description: "Référence de l'API atrion : Parties et affiliations. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parties et affiliations

Parties (personne, entreprise, communauté) et leurs membres avec rôle et part.

<div class="atrion-karten" markdown>
[**party_find_duplicates** `POST /op/party.find_duplicates` Trouve les doublons possibles avant la création : contacts par nom normalisé avec NPA, date de naissance ou IDE, et communautés ayant les mêmes membres.](party_find_duplicates.md)
[**party_search** `GET /parties` Recherche les parties par filtre, texte libre et tri.](party_search.md)
[**party_create** `POST /parties` Crée une partie.](party_create.md)
[**party_read** `GET /parties/{id}` Lit une partie par son id, avec tous les champs que l'API affiche.](party_read.md)
[**party_update** `PATCH /parties/{id}` Modifie des champs de la partie.](party_update.md)
[**party_archive** `POST /parties/{id}/archive` Archive une partie.](party_archive.md)
[**party_delete_mistake** `POST /parties/{id}/delete_mistake` Supprime définitivement une partie saisie par erreur : seulement tant qu'aucun mandat, bail, garantie de loyer ou immeuble n'y renvoie, avec ses affiliations et l'adresse d'une communauté.](party_delete_mistake.md)
[**party_move** `POST /parties/{id}/move` Déménage une partie vers une nouvelle adresse à partir d'une date.](party_move.md)
[**membership_search** `GET /memberships` Recherche les affiliations par filtre, texte libre et tri.](membership_search.md)
[**membership_create** `POST /memberships` Crée une affiliation.](membership_create.md)
[**membership_read** `GET /memberships/{id}` Lit une affiliation par son id, avec tous les champs que l'API affiche.](membership_read.md)
[**membership_correct** `POST /memberships/{id}/correct` Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire.](membership_correct.md)
[**membership_end** `POST /memberships/{id}/end` Termine une affiliation à une date avec un motif, éventuellement avec un successeur.](membership_end.md)
</div>
