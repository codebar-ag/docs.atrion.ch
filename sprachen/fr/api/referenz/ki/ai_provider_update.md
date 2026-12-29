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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `api_key` | string |  | Clé du fournisseur, uniquement en entrée : elle est enregistrée chiffrée et n'est plus jamais affichée. |
| `chat_model` | string |  | Modèle de chat |
| `embedding_dimensions` | integer |  | Longueur des vecteurs du modèle d'embedding, p. ex. 1536. |
| `embedding_model` | string |  | Modèle d'embedding |
| `image_model` | string |  | Modèle qui crée ou lit des images, p. ex. gpt-image-2. |
| `kind` | string: `openai`, `anthropic`, `azure`, `compatible` |  | Interface du fournisseur. Une autre supprime la clé, sauf si api_key en indique une nouvelle. |
| `name` | string |  | Nom |
| `ocr_model` | string |  | Modèle de Mistral qui lit les scans et les photos (Document AI) : mistral-ocr-latest chez Mistral, chez Azure Foundry le nom du déploiement, p. ex. mistral-document-ai-2512. |
| `personal_data_allowed` | boolean |  | Le fournisseur peut recevoir des valeurs des enregistrements. Uniquement avec un contrat de sous-traitance des données. |
| `recipient_area` | string: `eea_ch`, `open` |  | Lorsque le destinataire ne s'engage que pour une zone, ou pour aucune. |
| `recipient_country` | Valeur : id ou code |  | L'État dans lequel le destinataire traite des données personnelles ; les renseignements sur une personne le mentionnent. |
| `recipient_safeguard` | string |  | Ce qui protège les données hors de Suisse, par exemple le niveau de protection adéquat de l'État (annexe 1 OPDo) ou des clauses contractuelles types. |
| `sequence` | integer |  | Séquence |
| `speech_model` | string |  | Modèle qui lit des textes à voix haute, p. ex. tts-1. |
| `transcription_model` | string |  | Modèle qui transforme la parole en texte, p. ex. whisper-1. |
| `url` | string |  | Adresse de l'API, publique et avec https. La clé appartient à son serveur : une adresse sur un autre la supprime, sauf si api_key en indique une nouvelle. L'autorisation pour les données personnelles prend fin aussi, sauf si personal_data_allowed est envoyé avec elle. |
