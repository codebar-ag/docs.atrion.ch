---
description: "Outils MCP d'atrion pour Parc immobilier : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parc immobilier

Immeubles, bâtiments et objets avec occupation et propriété, ainsi que la comparaison avec le RegBL. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `property_activate` | écriture | atrion Administrator | Active un immeuble en brouillon : son mandat est actif et son adresse complète. ([REST](../../api/referenz/portfolio/property_activate.md)) |
| `property_archive` | écriture | atrion Administrator | Archive un immeuble. ([REST](../../api/referenz/portfolio/property_archive.md)) |
| `property_create` | écriture | atrion User | Crée un immeuble. ([REST](../../api/referenz/portfolio/property_create.md)) |
| `property_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un immeuble saisi par erreur : seulement un brouillon sans écritures, avec ses bâtiments, objets, propriétaires et son compte analytique. ([REST](../../api/referenz/portfolio/property_delete_mistake.md)) |
| `property_end` | écriture | atrion Administrator | Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa propriété se terminent le même jour ; une fin à venir est seulement enregistrée jusque-là. ([REST](../../api/referenz/portfolio/property_end.md)) |
| `property_reactivate` | écriture | atrion Administrator | Annule la fin d'un immeuble non archivé, même une fin à venir : il est en brouillon ou actif comme avant, avec sa propriété, son occupation et ses loyers théoriques, et les baux remis continuent comme avant. ([REST](../../api/referenz/portfolio/property_reactivate.md)) |
| `property_read` | lecture | atrion User | Lit un immeuble par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/property_read.md)) |
| `property_request_activation` | écriture | atrion User | Demande aux administrateurs responsables de ses équipes, sinon à tous, de vérifier et d'activer un immeuble en brouillon : une tâche pour chacun. ([REST](../../api/referenz/portfolio/property_request_activation.md)) |
| `property_search` | lecture | atrion User | Recherche les immeubles par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/property_search.md)) |
| `property_update` | écriture | atrion User | Modifie des champs de l'immeuble. ([REST](../../api/referenz/portfolio/property_update.md)) |
| `property_vat_share` | lecture | atrion User | Part soumise à l'option d'un immeuble à une date de référence pour l'impôt préalable, selon la surface et selon le loyer net. ([REST](../../api/referenz/portfolio/property_vat_share.md)) |
| `building_archive` | écriture | atrion Administrator | Archive un bâtiment. ([REST](../../api/referenz/portfolio/building_archive.md)) |
| `building_create` | écriture | atrion User | Crée un bâtiment. ([REST](../../api/referenz/portfolio/building_create.md)) |
| `building_gwr_lookup` | écriture | atrion User | Recherche un bâtiment dans le registre fédéral des bâtiments et des logements (RegBL) : par son EGID s'il est défini, sinon par rue, numéro et NPA. ([REST](../../api/referenz/portfolio/building_gwr_lookup.md)) |
| `building_read` | lecture | atrion User | Lit un bâtiment par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/building_read.md)) |
| `building_search` | lecture | atrion User | Recherche les bâtiments par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/building_search.md)) |
| `building_update` | écriture | atrion User | Modifie des champs du bâtiment. ([REST](../../api/referenz/portfolio/building_update.md)) |
| `unit_gwr_suggest` | écriture | atrion User | Propose l'EWID des objets d'un bâtiment dont le type a un EWID et qui n'en ont pas encore : les logements du RegBL pour l'EGID du bâtiment sont comparés à chaque objet selon l'étage, les pièces, la surface (±5 %) et le numéro de logement. ([REST](../../api/referenz/portfolio/unit_gwr_suggest.md)) |
| `occupancy_split_vacancy` | écriture | atrion User | Modifie la vacance d'un objet à partir d'un jour : la vacance de ce jour se termine la veille et une nouvelle commence avec le nouveau motif. ([REST](../../api/referenz/portfolio/occupancy_split_vacancy.md)) |
| `unit_archive` | écriture | atrion Administrator | Archive un objet avec son dernier jour et un motif : son occupation se termine ce jour-là et son statut est terminé. ([REST](../../api/referenz/portfolio/unit_archive.md)) |
| `unit_create` | écriture | atrion User | Crée un objet. ([REST](../../api/referenz/portfolio/unit_create.md)) |
| `unit_create_many` | écriture | atrion User | Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. un nouveau bâtiment avec ses appartements et places de parc. ([REST](../../api/referenz/portfolio/unit_create_many.md)) |
| `unit_read` | lecture | atrion User | Lit un objet par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/unit_read.md)) |
| `unit_search` | lecture | atrion User | Recherche les objets par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/unit_search.md)) |
| `unit_update` | écriture | atrion User | Modifie des champs de l'objet. ([REST](../../api/referenz/portfolio/unit_update.md)) |
| `occupancy_correct` | écriture | atrion User | Corrige le motif, le début, la fin prévue ou « disponible dès » d'une vacance saisie par erreur, avec une note obligatoire pour son historique. ([REST](../../api/referenz/portfolio/occupancy_correct.md)) |
| `occupancy_read` | lecture | atrion User | Lit une occupation par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/occupancy_read.md)) |
| `occupancy_search` | lecture | atrion User | Recherche les occupations par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/occupancy_search.md)) |
| `ownership_correct` | écriture | atrion User | Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, avec une note obligatoire. ([REST](../../api/referenz/portfolio/ownership_correct.md)) |
| `ownership_create` | écriture | atrion User | Crée une propriété. ([REST](../../api/referenz/portfolio/ownership_create.md)) |
| `ownership_end` | écriture | atrion User | Termine une propriété à un jour donné avec un motif, pour une vente ou une succession, au besoin avec le successeur dès le lendemain. ([REST](../../api/referenz/portfolio/ownership_end.md)) |
| `ownership_read` | lecture | atrion User | Lit une propriété par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/ownership_read.md)) |
| `ownership_search` | lecture | atrion User | Recherche les propriétés par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/ownership_search.md)) |
| `unit_ownership_correct` | écriture | atrion User | Corrige la part, les dates, le motif de fin ou le fait que le propriétaire y habite, d'une propriété d'objet saisie de façon erronée, avec une note obligatoire. ([REST](../../api/referenz/portfolio/unit_ownership_correct.md)) |
| `unit_ownership_create` | écriture | atrion User | Crée un propriétaire d'un objet. ([REST](../../api/referenz/portfolio/unit_ownership_create.md)) |
| `unit_ownership_end` | écriture | atrion User | Change le propriétaire d'un objet en propriété par étages : termine la propriété à une date avec un motif, éventuellement avec le successeur dès le lendemain. ([REST](../../api/referenz/portfolio/unit_ownership_end.md)) |
| `unit_ownership_read` | lecture | atrion User | Lit un propriétaire d'un objet par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/portfolio/unit_ownership_read.md)) |
| `unit_ownership_search` | lecture | atrion User | Recherche les propriétaires des objets par filtre, texte libre et tri. ([REST](../../api/referenz/portfolio/unit_ownership_search.md)) |
| `gwr_missing` | lecture | atrion User | La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur type en a un) des immeubles en brouillon ou actifs, chacun avec sa proposition ouverte issue de building.gwr_lookup ou unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_missing.md)) |
| `gwr_search` | lecture | atrion User | Recherche dans le Registre fédéral des bâtiments et des logements (RegBL) par EGID ou par rue, numéro et NPA, aussi pour un bâtiment qu'atrion n'a pas encore ; ne modifie rien. ([REST](../../api/referenz/portfolio/gwr_search.md)) |
| `gwr_take` | écriture | atrion User | Reprend une proposition RegBL de la liste de contrôle : pour un bâtiment l'EGID, l'année de construction et les étages comme building.gwr_lookup, pour un objet l'EWID et ses numéros de logement vides comme unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_take.md)) |
