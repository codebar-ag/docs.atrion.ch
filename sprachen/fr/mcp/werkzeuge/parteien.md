---
description: "Outils MCP d'atrion pour Parties et affiliations : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parties et affiliations

Parties (personne, entreprise, communauté) et leurs membres avec rôle et part. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `party_archive` | écriture | atrion User | Archive une partie. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | écriture | atrion User | Crée une partie. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_delete_mistake` | écriture | atrion Administrator | Supprime définitivement une partie saisie par erreur : seulement tant qu'aucun mandat, bail, garantie de loyer ou immeuble n'y renvoie, avec ses affiliations et l'adresse d'une communauté. ([REST](../../api/referenz/parteien/party_delete_mistake.md)) |
| `party_find_duplicates` | lecture | atrion User | Trouve les doublons possibles avant la création : contacts par nom normalisé avec NPA, date de naissance ou IDE, et communautés ayant les mêmes membres. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | écriture | atrion User | Déménage une partie vers une nouvelle adresse à partir d'une date. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lecture | atrion User | Lit une partie par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lecture | atrion User | Recherche les parties par filtre, texte libre et tri. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | écriture | atrion User | Modifie des champs de la partie. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | écriture | atrion User | Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | écriture | atrion User | Crée une affiliation. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | écriture | atrion User | Termine une affiliation à une date avec un motif, éventuellement avec un successeur. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lecture | atrion User | Lit une affiliation par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lecture | atrion User | Recherche les affiliations par filtre, texte libre et tri. ([REST](../../api/referenz/parteien/membership_search.md)) |
