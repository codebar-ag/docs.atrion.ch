---
description: "Outils MCP d'atrion pour IA : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

Les fournisseurs d'IA, leurs utilisations et la consommation de jetons. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `ai_ask` | écriture | atrion Administrator | Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse. ([REST](../../api/referenz/ki/ai_ask.md)) |
| `ai_provider_archive` | écriture | atrion Administrator | Archive un fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | écriture | atrion Administrator | Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | écriture | atrion Administrator | Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont plus prêtes. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | écriture | atrion Administrator | Crée un fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | lecture | atrion Administrator | Lit un fournisseur d'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lecture | atrion Administrator | Recherche les fournisseurs d'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | écriture | atrion Administrator | Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | écriture | atrion Administrator | Modifie des champs du fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_provider_use_for_fitting` | écriture | atrion Administrator | Choisit le fournisseur d'IA pour chaque utilisation sans fournisseur qu'il peut servir. ([REST](../../api/referenz/ki/ai_provider_use_for_fitting.md)) |
| `ai_use_read` | lecture | atrion Administrator | Lit une utilisation de l'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lecture | atrion Administrator | Recherche les utilisations de l'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | écriture | atrion Administrator | Modifie des champs de l'utilisation de l'IA. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_calculate_costs` | écriture | atrion Administrator | Calcule les coûts des appels qui n'en ont pas (cost_state missing) et pour lesquels la liste de prix a maintenant un prix. ([REST](../../api/referenz/ki/ai_usage_calculate_costs.md)) |
| `ai_usage_read` | lecture | atrion Administrator | Lit une entrée de la consommation de jetons par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_search` | lecture | atrion Administrator | Recherche les entrées de la consommation de jetons par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
| `ai_model_create` | écriture | atrion Administrator | Crée un modèle d'IA. ([REST](../../api/referenz/ki/ai_model_create.md)) |
| `ai_model_read` | lecture | atrion Administrator | Lit un modèle d'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_model_read.md)) |
| `ai_model_search` | lecture | atrion Administrator | Recherche les modèles d'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_model_search.md)) |
| `ai_model_update` | écriture | atrion Administrator | Modifie des champs du modèle d'IA. ([REST](../../api/referenz/ki/ai_model_update.md)) |
| `ai_price_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un prix saisi par erreur : seulement tant qu'aucun appel n'a été calculé avec lui. ([REST](../../api/referenz/ki/ai_price_delete_mistake.md)) |
| `ai_price_read` | lecture | atrion Administrator | Lit un prix d'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_price_read.md)) |
| `ai_price_search` | lecture | atrion Administrator | Recherche les prix d'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_price_search.md)) |
| `ai_closing_close` | écriture | atrion Administrator | Clôture un mois : fixe définitivement son utilisation de l'IA et ses coûts pour la facture. ([REST](../../api/referenz/ki/ai_closing_close.md)) |
| `ai_closing_read` | lecture | atrion Administrator | Lit un justificatif mensuel de l'utilisation de l'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_closing_read.md)) |
| `ai_closing_search` | lecture | atrion Administrator | Recherche les justificatifs mensuels de l'utilisation de l'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_closing_search.md)) |
