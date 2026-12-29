---
description: "Référence de l'API atrion : Parc immobilier. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parc immobilier

Immeubles, bâtiments et objets avec occupation et propriété, ainsi que la comparaison avec le RegBL.

<div class="atrion-karten" markdown>
[**property_search** `GET /properties` Recherche les immeubles par filtre, texte libre et tri.](property_search.md)
[**property_create** `POST /properties` Crée un immeuble.](property_create.md)
[**property_read** `GET /properties/{id}` Lit un immeuble par son id, avec tous les champs que l'API affiche.](property_read.md)
[**property_update** `PATCH /properties/{id}` Modifie des champs de l'immeuble.](property_update.md)
[**property_activate** `POST /properties/{id}/activate` Active un immeuble en brouillon : son mandat est actif et son adresse complète.](property_activate.md)
[**property_archive** `POST /properties/{id}/archive` Archive un immeuble.](property_archive.md)
[**property_delete_mistake** `POST /properties/{id}/delete_mistake` Supprime définitivement un immeuble saisi par erreur : seulement un brouillon sans écritures, avec ses bâtiments, objets, propriétaires et son compte analytique.](property_delete_mistake.md)
[**property_end** `POST /properties/{id}/end` Termine un immeuble en brouillon ou actif à un jour donné, avec un motif : son occupation et sa propriété se terminent le même jour ; une fin à venir est seulement enregistrée jusque-là.](property_end.md)
[**property_reactivate** `POST /properties/{id}/reactivate` Annule la fin d'un immeuble non archivé, même une fin à venir : il est en brouillon ou actif comme avant, avec sa propriété, son occupation et ses loyers théoriques, et les baux remis continuent comme avant.](property_reactivate.md)
[**property_request_activation** `POST /properties/{id}/request_activation` Demande aux administrateurs responsables de ses équipes, sinon à tous, de vérifier et d'activer un immeuble en brouillon : une tâche pour chacun.](property_request_activation.md)
[**property_vat_share** `POST /properties/{id}/vat_share` Part soumise à l'option d'un immeuble à une date de référence pour l'impôt préalable, selon la surface et selon le loyer net.](property_vat_share.md)
[**building_search** `GET /buildings` Recherche les bâtiments par filtre, texte libre et tri.](building_search.md)
[**building_create** `POST /buildings` Crée un bâtiment.](building_create.md)
[**building_read** `GET /buildings/{id}` Lit un bâtiment par son id, avec tous les champs que l'API affiche.](building_read.md)
[**building_update** `PATCH /buildings/{id}` Modifie des champs du bâtiment.](building_update.md)
[**building_archive** `POST /buildings/{id}/archive` Archive un bâtiment.](building_archive.md)
[**building_gwr_lookup** `POST /buildings/{id}/gwr_lookup` Recherche un bâtiment dans le registre fédéral des bâtiments et des logements (RegBL) : par son EGID s'il est défini, sinon par rue, numéro et NPA.](building_gwr_lookup.md)
[**unit_gwr_suggest** `POST /buildings/{id}/gwr_suggest` Propose l'EWID des objets d'un bâtiment dont le type a un EWID et qui n'en ont pas encore : les logements du RegBL pour l'EGID du bâtiment sont comparés à chaque objet selon l'étage, les pièces, la surface (±5 %) et le numéro de logement.](unit_gwr_suggest.md)
[**unit_create_many** `POST /op/unit.create_many` Crée jusqu'à 500 objets en une fois, tous ou aucun, p. ex. un nouveau bâtiment avec ses appartements et places de parc.](unit_create_many.md)
[**unit_search** `GET /units` Recherche les objets par filtre, texte libre et tri.](unit_search.md)
[**unit_create** `POST /units` Crée un objet.](unit_create.md)
[**unit_read** `GET /units/{id}` Lit un objet par son id, avec tous les champs que l'API affiche.](unit_read.md)
[**unit_update** `PATCH /units/{id}` Modifie des champs de l'objet.](unit_update.md)
[**unit_archive** `POST /units/{id}/archive` Archive un objet avec son dernier jour et un motif : son occupation se termine ce jour-là et son statut est terminé.](unit_archive.md)
[**occupancy_split_vacancy** `POST /units/{id}/split_vacancy` Modifie la vacance d'un objet à partir d'un jour : la vacance de ce jour se termine la veille et une nouvelle commence avec le nouveau motif.](occupancy_split_vacancy.md)
[**occupancy_search** `GET /occupancies` Recherche les occupations par filtre, texte libre et tri.](occupancy_search.md)
[**occupancy_read** `GET /occupancies/{id}` Lit une occupation par son id, avec tous les champs que l'API affiche.](occupancy_read.md)
[**occupancy_correct** `POST /occupancies/{id}/correct` Corrige le motif, le début, la fin prévue ou « disponible dès » d'une vacance saisie par erreur, avec une note obligatoire pour son historique.](occupancy_correct.md)
[**ownership_search** `GET /ownerships` Recherche les propriétés par filtre, texte libre et tri.](ownership_search.md)
[**ownership_create** `POST /ownerships` Crée une propriété.](ownership_create.md)
[**ownership_read** `GET /ownerships/{id}` Lit une propriété par son id, avec tous les champs que l'API affiche.](ownership_read.md)
[**ownership_correct** `POST /ownerships/{id}/correct` Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, avec une note obligatoire.](ownership_correct.md)
[**ownership_end** `POST /ownerships/{id}/end` Termine une propriété à un jour donné avec un motif, pour une vente ou une succession, au besoin avec le successeur dès le lendemain.](ownership_end.md)
[**unit_ownership_search** `GET /unit_ownerships` Recherche les propriétaires des objets par filtre, texte libre et tri.](unit_ownership_search.md)
[**unit_ownership_create** `POST /unit_ownerships` Crée un propriétaire d'un objet.](unit_ownership_create.md)
[**unit_ownership_read** `GET /unit_ownerships/{id}` Lit un propriétaire d'un objet par son id, avec tous les champs que l'API affiche.](unit_ownership_read.md)
[**unit_ownership_correct** `POST /unit_ownerships/{id}/correct` Corrige la part, les dates, le motif de fin ou le fait que le propriétaire y habite, d'une propriété d'objet saisie de façon erronée, avec une note obligatoire.](unit_ownership_correct.md)
[**unit_ownership_end** `POST /unit_ownerships/{id}/end` Change le propriétaire d'un objet en propriété par étages : termine la propriété à une date avec un motif, éventuellement avec le successeur dès le lendemain.](unit_ownership_end.md)
[**gwr_missing** `POST /op/gwr.missing` La liste de contrôle des identifiants RegBL manquants : bâtiments sans EGID et objets sans EWID (lorsque leur type en a un) des immeubles en brouillon ou actifs, chacun avec sa proposition ouverte issue de building.gwr_lookup ou unit.gwr_suggest.](gwr_missing.md)
[**gwr_search** `POST /op/gwr.search` Recherche dans le Registre fédéral des bâtiments et des logements (RegBL) par EGID ou par rue, numéro et NPA, aussi pour un bâtiment qu'atrion n'a pas encore ; ne modifie rien.](gwr_search.md)
[**gwr_take** `POST /op/gwr.take` Reprend une proposition RegBL de la liste de contrôle : pour un bâtiment l'EGID, l'année de construction et les étages comme building.gwr_lookup, pour un objet l'EWID et ses numéros de logement vides comme unit.gwr_suggest.](gwr_take.md)
</div>
