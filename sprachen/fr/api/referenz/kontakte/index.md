---
description: "Référence de l'API atrion : Contacts, adresses et relations. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contacts, adresses et relations

Personnes et entreprises avec leurs autres adresses et les relations entre elles, par exemple une curatelle.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Recherche les contacts par filtre, texte libre et tri.](contact_search.md)
[**contact_create** `POST /contacts` Crée un contact.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Lit un contact par son id, avec tous les champs que l'API affiche.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Modifie des champs du contact.](contact_update.md)
[**contact_anonymise** `POST /contacts/{id}/anonymise` Efface définitivement les données personnelles d'un contact (art.](contact_anonymise.md)
[**contact_anonymise_preview** `POST /contacts/{id}/anonymise_preview` Montre ce que l'anonymisation d'un contact viderait, ce qui reste et pourquoi, et chaque raison qui l'empêche (bail en cours, conservation d'un mandat).](contact_anonymise_preview.md)
[**contact_archive** `POST /contacts/{id}/archive` Archive un contact.](contact_archive.md)
[**contact_data_report** `POST /contacts/{id}/data_report` Crée les renseignements complets sur une personne selon l'art.](contact_data_report.md)
[**contact_merge** `POST /contacts/{id}/merge` Fusionne des doublons en un seul contact avec la fusion d'Odoo : affiliations, adresses, communications, comptes bancaires, mandats et historique passent au contact qui reste, les doublons sont supprimés.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Déménage un contact vers une nouvelle adresse principale à partir d'une date.](contact_move.md)
[**contact_set_dispute_note** `POST /contacts/{id}/set_dispute_note` Ajoute, modifie ou supprime la mention du caractère litigieux d'un contact (art.](contact_set_dispute_note.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Met à jour une entreprise à partir de ZEFIX, l'index central des raisons de commerce des registres du commerce suisses : par son IDE, sinon par son nom lorsqu'exactement une entrée porte exactement ce nom.](contact_update_from_zefix.md)
[**contact_address_list** `POST /op/contact.address_list` Liste les locataires, propriétaires et membres avec le bloc d'adresse d'une lettre (Poste suisse), en PDF ou CSV, pour les mandats que l'utilisateur voit.](contact_address_list.md)
[**contact_birthday_list** `POST /op/contact.birthday_list` Liste les anniversaires des locataires, propriétaires et membres sur une période, en PDF ou CSV, pour les mandats que l'utilisateur voit.](contact_birthday_list.md)
[**address_search** `GET /addresses` Recherche les adresses par filtre, texte libre et tri.](address_search.md)
[**address_create** `POST /addresses` Crée une adresse.](address_create.md)
[**address_read** `GET /addresses/{id}` Lit une adresse par son id, avec tous les champs que l'API affiche.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Modifie des champs de l'adresse.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archive une adresse.](address_archive.md)
[**relation_search** `GET /relations` Recherche les relations par filtre, texte libre et tri.](relation_search.md)
[**relation_create** `POST /relations` Crée une relation.](relation_create.md)
[**relation_read** `GET /relations/{id}` Lit une relation par son id, avec tous les champs que l'API affiche.](relation_read.md)
[**relation_update** `PATCH /relations/{id}` Modifie des champs de la relation.](relation_update.md)
[**relation_correct** `POST /relations/{id}/correct` Corrige après coup le type ou les dates d'une relation, avec une note obligatoire.](relation_correct.md)
[**relation_end** `POST /relations/{id}/end` Met fin à une relation à une date, avec un motif.](relation_end.md)
[**communication_normalize** `POST /op/communication.normalize` Formate et vérifie les numéros de téléphone et les adresses e-mail exactement comme atrion le fait lorsqu'un contact les enregistre : les numéros en E.164 selon le pays, les adresses e-mail en minuscules.](communication_normalize.md)
</div>
