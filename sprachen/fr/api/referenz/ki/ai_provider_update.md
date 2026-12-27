---
description: "atrion API ai_provider_update (PATCH /ai_providers/{id}): Modifie des champs du fournisseur d'IA."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_update

`PATCH /api/atrion/v1/ai_providers/{id}`

Modifie des champs du fournisseur d'IA. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_provider.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `name` | string |  | Nom |
| `kind` | string: `openai`, `anthropic`, `azure`, `compatible` |  | Interface du fournisseur. Compatible OpenAI : tout service avec l'interface d'OpenAI (Mistral, Ollama, Qwen, serveurs propres) à une adresse HTTPS publique. Azure Foundry : une ressource avec n'importe lequel de ses modèles. |
| `url` | string |  | Adresse de l'API sans / à la fin, p. ex. https://api.openai.com/v1. Pour Azure Foundry, n'importe quelle adresse de la ressource, p. ex. https://example.services.ai.azure.com. |
| `chat_model` | string |  | Modèle de chat |
| `embedding_model` | string |  | Modèle d'embedding |
| `embedding_dimensions` | integer |  | Longueur des vecteurs du modèle d'embedding, p. ex. 1536. |
| `speech_model` | string |  | Modèle qui lit des textes à voix haute, p. ex. tts-1. |
| `transcription_model` | string |  | Modèle qui transforme la parole en texte, p. ex. whisper-1. |
| `image_model` | string |  | Modèle qui crée ou lit des images, p. ex. gpt-image-2. |
| `ocr_model` | string |  | Modèle de Mistral qui lit les scans et les photos (Document AI) : mistral-ocr-latest chez Mistral, chez Azure Foundry le nom du déploiement, p. ex. mistral-document-ai-2512. |
| `personal_data_allowed` | boolean |  | Le fournisseur peut recevoir des valeurs des enregistrements. Uniquement avec un contrat de sous-traitance des données. |
| `sequence` | integer |  | Séquence |
| `recipient_country` | Valeur : id ou code |  | L'État dans lequel le destinataire traite des données personnelles ; les renseignements sur une personne le mentionnent. |
| `recipient_area` | string: `eea_ch`, `open` |  | Lorsque le destinataire ne s'engage que pour une zone, ou pour aucune. |
| `recipient_safeguard` | string |  | Ce qui protège les données hors de Suisse, par exemple le niveau de protection adéquat de l'État (annexe 1 OPDo) ou des clauses contractuelles types. |
