---
description: "Outils MCP d'atrion pour IA : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# IA

Les fournisseurs d'IA, leurs utilisations et la consommation de jetons. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `ai_provider_archive` | écriture | atrion Administrator | Archive un fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_archive.md)) |
| `ai_provider_check` | écriture | atrion Administrator | Demande au fournisseur d'IA ses modèles (GET <url>/models) et enregistre statut, heure et modèles. ([REST](../../api/referenz/ki/ai_provider_check.md)) |
| `ai_provider_clear_key` | écriture | atrion Administrator | Supprime la clé d'un fournisseur d'IA ; les utilisations qui en ont besoin ne sont plus prêtes. ([REST](../../api/referenz/ki/ai_provider_clear_key.md)) |
| `ai_provider_create` | écriture | atrion Administrator | Crée un fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_create.md)) |
| `ai_provider_read` | lecture | atrion Administrator | Lit un fournisseur d'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_provider_read.md)) |
| `ai_provider_search` | lecture | atrion Administrator | Recherche les fournisseurs d'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_provider_search.md)) |
| `ai_provider_set_key` | écriture | atrion Administrator | Définit ou remplace la clé d'un fournisseur d'IA et vérifie aussitôt le fournisseur. ([REST](../../api/referenz/ki/ai_provider_set_key.md)) |
| `ai_provider_update` | écriture | atrion Administrator | Modifie des champs du fournisseur d'IA. ([REST](../../api/referenz/ki/ai_provider_update.md)) |
| `ai_use_credentials` | écriture | atrion Administrator | Donne à un client ce qu'il lui faut pour appeler lui-même le fournisseur d'IA d'une utilisation : fournisseur, modèle et clé, scellée pour une clé publique à usage unique du client (HPKE). ([REST](../../api/referenz/ki/ai_use_credentials.md)) |
| `ai_use_read` | lecture | atrion Administrator | Lit une utilisation de l'IA par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_use_read.md)) |
| `ai_use_search` | lecture | atrion Administrator | Recherche les utilisations de l'IA par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_use_search.md)) |
| `ai_use_update` | écriture | atrion Administrator | Modifie des champs de l'utilisation de l'IA. ([REST](../../api/referenz/ki/ai_use_update.md)) |
| `ai_usage_read` | lecture | atrion Administrator | Lit une entrée de la consommation de jetons par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/ki/ai_usage_read.md)) |
| `ai_usage_record` | écriture | atrion Administrator | Enregistre un appel d'un fournisseur d'IA fait par un client lui-même : utilisation, fournisseur, modèle et jetons de la question et de la réponse, ainsi que, si le client les envoie, statut, durée, question, réponse, erreur et l'enregistrement concerné. ([REST](../../api/referenz/ki/ai_usage_record.md)) |
| `ai_usage_search` | lecture | atrion Administrator | Recherche les entrées de la consommation de jetons par filtre, texte libre et tri. ([REST](../../api/referenz/ki/ai_usage_search.md)) |
