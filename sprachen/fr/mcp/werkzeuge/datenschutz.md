---
description: "Outils MCP d'atrion pour Protection des données : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Protection des données

Saisir, vérifier, traiter et clôturer les demandes des personnes concernées. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `privacy_request_archive` | écriture | atrion_privacy.group_person_export | Archive une demande de protection des données. ([REST](../../api/referenz/datenschutz/privacy_request_archive.md)) |
| `privacy_request_complete` | écriture | atrion_privacy.group_person_export | Clôture une demande une fois la réponse envoyée. ([REST](../../api/referenz/datenschutz/privacy_request_complete.md)) |
| `privacy_request_create` | écriture | atrion_privacy.group_person_export | Crée une demande de protection des données. ([REST](../../api/referenz/datenschutz/privacy_request_create.md)) |
| `privacy_request_delete_mistake` | écriture | atrion Administrator | Supprime définitivement une demande de protection des données saisie par erreur : seulement tant qu'elle n'a pas reçu de réponse. ([REST](../../api/referenz/datenschutz/privacy_request_delete_mistake.md)) |
| `privacy_request_read` | lecture | atrion_privacy.group_person_export | Lit une demande de protection des données par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/datenschutz/privacy_request_read.md)) |
| `privacy_request_refuse` | écriture | atrion_privacy.group_person_export | Refuse une demande ouverte avec un motif, par exemple sans preuve de l'identité. ([REST](../../api/referenz/datenschutz/privacy_request_refuse.md)) |
| `privacy_request_search` | lecture | atrion_privacy.group_person_export | Recherche les demandes de protection des données par filtre, texte libre et tri. ([REST](../../api/referenz/datenschutz/privacy_request_search.md)) |
| `privacy_request_update` | écriture | atrion_privacy.group_person_export | Modifie des champs de la demande de protection des données. ([REST](../../api/referenz/datenschutz/privacy_request_update.md)) |
| `privacy_request_verify_identity` | écriture | atrion_privacy.group_person_export | Enregistre comment l'identité de la personne a été vérifiée. ([REST](../../api/referenz/datenschutz/privacy_request_verify_identity.md)) |
