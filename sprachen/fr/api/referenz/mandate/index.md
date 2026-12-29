---
description: "Référence de l'API atrion : Mandats. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandats

Créer, rechercher et modifier des mandats et les conduire tout au long de leur cycle de vie.

<div class="atrion-karten" markdown>
[**mandate_search** `GET /mandates` Recherche les mandats par filtre, texte libre et tri.](mandate_search.md)
[**mandate_create** `POST /mandates` Crée un mandat.](mandate_create.md)
[**mandate_read** `GET /mandates/{id}` Lit un mandat par son id, avec tous les champs que l'API affiche.](mandate_read.md)
[**mandate_update** `PATCH /mandates/{id}` Modifie des champs du mandat.](mandate_update.md)
[**mandate_activate** `POST /mandates/{id}/activate` Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début).](mandate_activate.md)
[**mandate_archive** `POST /mandates/{id}/archive` Archive un mandat.](mandate_archive.md)
[**mandate_delete_mistake** `POST /mandates/{id}/delete_mistake` Supprime définitivement un mandat saisi par erreur : seulement un brouillon sans immeubles ni documents ; sa société reste, archivée.](mandate_delete_mistake.md)
[**mandate_reactivate** `POST /mandates/{id}/reactivate` Annule une résiliation, ou rend de nouveau actif un mandat archivé.](mandate_reactivate.md)
[**mandate_request_activation** `POST /mandates/{id}/request_activation` Demande aux administrateurs responsables de ses équipes, sinon à tous, de vérifier et d'activer un mandat en brouillon : une tâche pour chacun.](mandate_request_activation.md)
[**mandate_terminate** `POST /mandates/{id}/terminate` Résilie un mandat actif pour date_end, le dernier jour de sa gérance.](mandate_terminate.md)
</div>
