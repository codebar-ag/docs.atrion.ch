---
description: "Référence de l'API atrion : Protection des données. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Protection des données

Saisir, vérifier, traiter et clôturer les demandes des personnes concernées.

<div class="atrion-karten" markdown>
[**privacy_request_search** `GET /privacy_requests` Recherche les demandes de protection des données par filtre, texte libre et tri.](privacy_request_search.md)
[**privacy_request_create** `POST /privacy_requests` Crée une demande de protection des données.](privacy_request_create.md)
[**privacy_request_read** `GET /privacy_requests/{id}` Lit une demande de protection des données par son id, avec tous les champs que l'API affiche.](privacy_request_read.md)
[**privacy_request_update** `PATCH /privacy_requests/{id}` Modifie des champs de la demande de protection des données.](privacy_request_update.md)
[**privacy_request_archive** `POST /privacy_requests/{id}/archive` Archive une demande de protection des données.](privacy_request_archive.md)
[**privacy_request_complete** `POST /privacy_requests/{id}/complete` Clôture une demande une fois la réponse envoyée.](privacy_request_complete.md)
[**privacy_request_delete_mistake** `POST /privacy_requests/{id}/delete_mistake` Supprime définitivement une demande de protection des données saisie par erreur : seulement tant qu'elle n'a pas reçu de réponse.](privacy_request_delete_mistake.md)
[**privacy_request_refuse** `POST /privacy_requests/{id}/refuse` Refuse une demande ouverte avec un motif, par exemple sans preuve de l'identité.](privacy_request_refuse.md)
[**privacy_request_verify_identity** `POST /privacy_requests/{id}/verify_identity` Enregistre comment l'identité de la personne a été vérifiée.](privacy_request_verify_identity.md)
</div>
