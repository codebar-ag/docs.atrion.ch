---
description: "Référence de l'API atrion : IA. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

Les fournisseurs d'IA, leurs utilisations et la consommation de jetons.

<div class="atrion-karten" markdown>
[**ai_ask** `POST /ai/ask` Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse.](ai_ask.md)
[**ai_provider_search** `GET /ai_providers` Recherche les fournisseurs d'IA par filtre, texte libre et tri.](ai_provider_search.md)
[**ai_provider_create** `POST /ai_providers` Crée un fournisseur d'IA.](ai_provider_create.md)
[**ai_provider_read** `GET /ai_providers/{id}` Lit un fournisseur d'IA par son id, avec tous les champs que l'API affiche.](ai_provider_read.md)
[**ai_provider_update** `PATCH /ai_providers/{id}` Modifie des champs du fournisseur d'IA.](ai_provider_update.md)
[**ai_provider_archive** `POST /ai_providers/{id}/archive` Archive un fournisseur d'IA.](ai_provider_archive.md)
[**ai_provider_check** `POST /ai_providers/{id}/check` Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles.](ai_provider_check.md)
[**ai_provider_clear_key** `POST /ai_providers/{id}/clear_key` Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont plus prêtes.](ai_provider_clear_key.md)
[**ai_provider_set_key** `POST /ai_providers/{id}/set_key` Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur.](ai_provider_set_key.md)
[**ai_provider_use_for_fitting** `POST /ai_providers/{id}/use_for_fitting` Choisit le fournisseur d'IA pour chaque utilisation sans fournisseur qu'il peut servir.](ai_provider_use_for_fitting.md)
[**ai_use_search** `GET /ai_uses` Recherche les utilisations de l'IA par filtre, texte libre et tri.](ai_use_search.md)
[**ai_use_read** `GET /ai_uses/{id}` Lit une utilisation de l'IA par son id, avec tous les champs que l'API affiche.](ai_use_read.md)
[**ai_use_update** `PATCH /ai_uses/{id}` Modifie des champs de l'utilisation de l'IA.](ai_use_update.md)
[**ai_usage_search** `GET /ai_usages` Recherche les entrées de la consommation de jetons par filtre, texte libre et tri.](ai_usage_search.md)
[**ai_usage_read** `GET /ai_usages/{id}` Lit une entrée de la consommation de jetons par son id, avec tous les champs que l'API affiche.](ai_usage_read.md)
[**ai_usage_calculate_costs** `POST /op/ai_usage.calculate_costs` Calcule les coûts des appels qui n'en ont pas (cost_state missing) et pour lesquels la liste de prix a maintenant un prix.](ai_usage_calculate_costs.md)
[**ai_model_search** `GET /ai_models` Recherche les modèles d'IA par filtre, texte libre et tri.](ai_model_search.md)
[**ai_model_create** `POST /ai_models` Crée un modèle d'IA.](ai_model_create.md)
[**ai_model_read** `GET /ai_models/{id}` Lit un modèle d'IA par son id, avec tous les champs que l'API affiche.](ai_model_read.md)
[**ai_model_update** `PATCH /ai_models/{id}` Modifie des champs du modèle d'IA.](ai_model_update.md)
[**ai_price_search** `GET /ai_prices` Recherche les prix d'IA par filtre, texte libre et tri.](ai_price_search.md)
[**ai_price_create** `POST /ai_prices` Crée un prix d'IA.](ai_price_create.md)
[**ai_price_read** `GET /ai_prices/{id}` Lit un prix d'IA par son id, avec tous les champs que l'API affiche.](ai_price_read.md)
[**ai_price_update** `PATCH /ai_prices/{id}` Modifie des champs du prix d'IA.](ai_price_update.md)
[**ai_price_archive** `POST /ai_prices/{id}/archive` Archive un prix d'IA.](ai_price_archive.md)
[**ai_price_delete_mistake** `POST /ai_prices/{id}/delete_mistake` Supprime définitivement un prix saisi par erreur : seulement tant qu'aucun appel n'a été calculé avec lui.](ai_price_delete_mistake.md)
[**ai_closing_search** `GET /ai_closings` Recherche les justificatifs mensuels de l'utilisation de l'IA par filtre, texte libre et tri.](ai_closing_search.md)
[**ai_closing_read** `GET /ai_closings/{id}` Lit un justificatif mensuel de l'utilisation de l'IA par son id, avec tous les champs que l'API affiche.](ai_closing_read.md)
[**ai_closing_close** `POST /op/ai_closing.close` Clôture un mois : fixe définitivement son utilisation de l'IA et ses coûts pour la facture.](ai_closing_close.md)
</div>
