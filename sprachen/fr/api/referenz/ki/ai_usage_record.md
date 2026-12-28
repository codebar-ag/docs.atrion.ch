---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Enregistre un appel à un fournisseur d'IA qu'un client a fait lui-même, avec sa propre clé : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Enregistre un appel à un fournisseur d'IA qu'un client a fait lui-même, avec sa propre clé : utilisation, fournisseur, modèle et jetons de la question et de la réponse et, si le client les envoie, statut, durée, question, réponse, erreur et l'enregistrement concerné. atrion retire les clés et les jetons des textes, les raccourcit et les vide après les jours définis sous IA › Paramètres (ou ne garde que les nombres). Les coûts découlent de la liste de prix d'atrion. Uniquement atrion Administrator, le même droit que pour ai.ask. Un appel de ai.ask est déjà enregistré.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_usage_record` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_usage.record` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `cache_read_tokens` | integer |  | Partie de input_tokens que le fournisseur a lue dans son cache (OpenAI : cached_tokens, Anthropic : cache_read_input_tokens) ; elle a son propre prix. |
| `cache_write_tokens` | integer |  | Partie de input_tokens que le fournisseur a écrite dans son cache (OpenAI : cache_write_tokens, Anthropic : cache_creation_input_tokens). |
| `called_at` | date-time |  | Moment de l'appel au fournisseur (ISO 8601) ; vide : maintenant. |
| `duration_ms` | integer |  | Durée de l'appel, en millisecondes. |
| `error` | string |  | Pourquoi l'appel a échoué ; conservé comme request, 2'000 caractères. |
| `input_tokens` | integer | oui | Jetons de la question, y compris ceux du cache, tels que comptés par le fournisseur. |
| `model` | string | oui | Le modèle qui a répondu. |
| `output_tokens` | integer |  | Jetons de la réponse (réflexion comprise) ; 0 pour un embedding. |
| `pages` | integer |  | Pages lues par le fournisseur, pour un modèle facturé à la page (Mistral OCR : pages_processed). |
| `provider` | uuid | oui | Id du fournisseur appelé, un de ceux de ai_provider.search. |
| `provider_request_id` | string |  | Id que le fournisseur a donné à l'appel (p. ex. chatcmpl-…, msg_…), pour le retrouver chez lui. |
| `record_id` | objet |  | Id de cet enregistrement : son UUID ou le numéro d'une entrée d'un registre suisse. |
| `record_label` | string |  | Ce que concernait l'appel, dans les termes du client, p. ex. un enregistrement de l'import qui n'est pas encore dans atrion. |
| `record_model` | string |  | Nom technique de l'enregistrement d'atrion concerné par l'appel, p. ex. res.partner. |
| `request` | string |  | Ce qui a été envoyé au fournisseur (instructions et question), sans la clé. atrion supprime ce qui ressemble à une clé ou à un jeton, garde 50'000 caractères et vide le texte après le nombre de jours défini sous IA › Paramètres. |
| `response` | string |  | Ce que le fournisseur a répondu ; conservé comme request. |
| `source` | string |  | Application ou fonction qui a appelé, p. ex. importer. |
| `status` | string: `ok`, `error` |  | ok : le fournisseur a répondu ; error : il n'a pas répondu (statut d'erreur, aucune réponse, délai dépassé). |
| `use` | string | oui | Code de l'utilisation concernée par l'appel, p. ex. import_assist. |
