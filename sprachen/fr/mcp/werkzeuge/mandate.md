---
description: "Outils MCP d'atrion pour Mandats : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandats

Créer, rechercher et modifier des mandats et les conduire tout au long de leur cycle de vie. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `mandate_activate` | écriture | atrion Administrator | Active un mandat en brouillon après avoir vérifié ses données de base (nom, adresse, début). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | écriture | atrion Administrator | Archive un mandat. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | écriture | atrion User | Crée un mandat. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un mandat saisi par erreur : seulement un brouillon sans immeubles ni documents ; sa société reste, archivée. ([REST](../../api/referenz/mandate/mandate_delete_mistake.md)) |
| `mandate_reactivate` | écriture | atrion Administrator | Annule une résiliation, ou rend de nouveau actif un mandat archivé. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lecture | atrion User | Lit un mandat par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_request_activation` | écriture | atrion User | Demande aux administrateurs responsables de ses équipes, sinon à tous, de vérifier et d'activer un mandat en brouillon : une tâche pour chacun. ([REST](../../api/referenz/mandate/mandate_request_activation.md)) |
| `mandate_search` | lecture | atrion User | Recherche les mandats par filtre, texte libre et tri. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | écriture | atrion Administrator | Résilie un mandat actif pour date_end, le dernier jour de sa gérance. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | écriture | atrion User | Modifie des champs du mandat. ([REST](../../api/referenz/mandate/mandate_update.md)) |
