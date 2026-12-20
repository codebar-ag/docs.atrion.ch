---
description: "Outils MCP d'atrion pour Contacts, adresses et relations : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts, adresses et relations

Personnes et entreprises avec leurs autres adresses et les relations entre elles, par exemple une curatelle. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `contact_archive` | écriture | atrion Administrator | Archive un contact. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | écriture | atrion User | Crée un contact. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_merge` | écriture | atrion Administrator | Fusionne des doublons en un seul contact avec la fusion d'Odoo : affiliations, adresses, communications, comptes bancaires, mandats et historique passent au contact qui reste, les doublons sont supprimés. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | écriture | atrion User | Déménage un contact vers une nouvelle adresse principale à partir d'une date. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lecture | atrion User | Lit un contact par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lecture | atrion User | Recherche les contacts par filtre, texte libre et tri. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | écriture | atrion User | Modifie des champs du contact. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | écriture | atrion User | Met à jour une entreprise à partir de ZEFIX, l'index central des raisons de commerce des registres du commerce suisses : par son IDE, sinon par son nom lorsqu'exactement une entrée porte exactement ce nom. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | écriture | atrion User | Archive une adresse. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | écriture | atrion User | Crée une adresse. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lecture | atrion User | Lit une adresse par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lecture | atrion User | Recherche les adresses par filtre, texte libre et tri. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | écriture | atrion User | Modifie des champs de l'adresse. ([REST](../../api/referenz/kontakte/address_update.md)) |
| `relation_correct` | écriture | atrion Administrator | Corrige après coup le type ou les dates d'une relation, avec une note obligatoire. ([REST](../../api/referenz/kontakte/relation_correct.md)) |
| `relation_create` | écriture | atrion User | Crée une relation. ([REST](../../api/referenz/kontakte/relation_create.md)) |
| `relation_end` | écriture | atrion User | Met fin à une relation à une date, avec un motif. ([REST](../../api/referenz/kontakte/relation_end.md)) |
| `relation_read` | lecture | atrion User | Lit une relation par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/kontakte/relation_read.md)) |
| `relation_search` | lecture | atrion User | Recherche les relations par filtre, texte libre et tri. ([REST](../../api/referenz/kontakte/relation_search.md)) |
| `relation_update` | écriture | atrion User | Modifie des champs de la relation. ([REST](../../api/referenz/kontakte/relation_update.md)) |
