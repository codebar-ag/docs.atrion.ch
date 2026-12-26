---
description: "Référence de l'API atrion : IA. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

Les fournisseurs d'IA, leurs utilisations et la consommation de jetons.

<div class="atrion-karten" markdown>
[**ai_provider_search** `GET /ai_providers` Recherche les fournisseurs d'IA par filtre, texte libre et tri.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Crée un fournisseur d'IA.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Lit un fournisseur d'IA par son id, avec tous les champs que l'API affiche.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Modifie des champs du fournisseur d'IA.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archive un fournisseur d'IA.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont plus prêtes.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur.](ai_provider_set_key.md)
[**ai_use_search** `GET /ai_uses` Recherche les utilisations de l'IA par filtre, texte libre et tri.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Lit une utilisation de l'IA par son id, avec tous les champs que l'API affiche.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Modifie des champs de l'utilisation de l'IA.](ai_use_update.md)
[**ai_use_credentials** `POST /op/ai_use.credentials` Donne à un client ce qu'il lui faut pour appeler lui-même le fournisseur d'IA d'une utilisation : fournisseur, modèle et clé, scellée pour une clé publique à usage unique du client (HPKE).](ai_use_credentials.md)
[**ai_usage_search** `GET /ai_usages` Recherche les entrées de la consommation de jetons par filtre, texte libre et tri.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Lit une entrée de la consommation de jetons par son id, avec tous les champs que l'API affiche.](ai_usage_read.md)
[**ai_usage_record** `POST /op/ai_usage.record` Enregistre un appel d'un fournisseur d'IA fait par un client lui-même : utilisation, fournisseur, modèle et jetons de la question et de la réponse, ainsi que, si le client les envoie, statut, durée, question, réponse, erreur et l'enregistrement concerné.](ai_usage_record.md)
</div>
