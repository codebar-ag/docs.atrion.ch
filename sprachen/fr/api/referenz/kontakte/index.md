---
description: "Référence de l'API atrion : Contacts et adresses. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts et adresses

Personnes et entreprises avec leurs autres adresses.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Recherche les contacts par filtre, texte libre et tri.](contact_search.md)
[**contact_create** `POST /contacts` Crée un contact.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Lit un contact par son id, avec tous les champs que l'API affiche.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Modifie des champs du contact.](contact_update.md)
[**contact_archive** `POST /contacts/{id}/archive` Archive un contact.](contact_archive.md)
[**contact_merge** `POST /contacts/{id}/merge` Fusionne des doublons en un seul contact avec la fusion d'Odoo : affiliations, adresses, communications, comptes bancaires, mandats et historique passent au contact qui reste, les doublons sont supprimés.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Déménage un contact vers une nouvelle adresse principale à partir d'une date.](contact_move.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Met à jour une entreprise à partir de ZEFIX, l'index central des raisons de commerce des registres du commerce suisses : par son IDE, sinon par son nom lorsqu'exactement une entrée porte exactement ce nom.](contact_update_from_zefix.md)
[**address_search** `GET /addresses` Recherche les adresses par filtre, texte libre et tri.](address_search.md)
[**address_create** `POST /addresses` Crée une adresse.](address_create.md)
[**address_read** `GET /addresses/{id}` Lit une adresse par son id, avec tous les champs que l'API affiche.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Modifie des champs de l'adresse.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archive une adresse.](address_archive.md)
</div>
