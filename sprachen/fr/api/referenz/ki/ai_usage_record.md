---
description: "atrion API ai_usage_record (POST /op/ai_usage.record): Enregistre un appel d'un fournisseur d'IA fait par un client lui-même : utilisation, fournisseur, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_record

`POST /api/atrion/v1/op/ai_usage.record`

Enregistre un appel d'un fournisseur d'IA fait par un client lui-même : utilisation, fournisseur, modèle et jetons de la question et de la réponse, ainsi que, si le client les envoie, statut, durée, question, réponse, erreur et l'enregistrement concerné. atrion supprime les clés et jetons des textes, les raccourcit et les vide après le nombre de jours défini sous IA › Paramètres (ou ne garde que les nombres). Les coûts découlent de la liste des prix d'atrion. Seulement atrion Administrator, le même droit que pour ai_use.credentials.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_usage_record` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_usage.record` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `use` | string | oui | Code de l'utilisation concernée par l'appel, p. ex. import_assist. |
| `provider` | uuid | oui | Id du fournisseur appelé, tel que donné par ai_use.credentials. |
| `model` | string | oui | Le modèle qui a répondu. |
| `input_tokens` | integer | oui | Jetons de la question, y compris ceux du cache, tels que comptés par le fournisseur. |
| `cache_read_tokens` | integer |  | Partie de input_tokens que le fournisseur a lue dans son cache (OpenAI : cached_tokens, Anthropic : cache_read_input_tokens) ; elle a son propre prix. |
| `cache_write_tokens` | integer |  | Partie de input_tokens que le fournisseur a écrite dans son cache (OpenAI : cache_write_tokens, Anthropic : cache_creation_input_tokens). |
| `output_tokens` | integer |  | Jetons de la réponse (réflexion comprise) ; 0 pour un embedding. |
| `pages` | integer |  | Pages lues par le fournisseur, pour un modèle facturé à la page (Mistral OCR : pages_processed). |
| `called_at` | date-time |  | Moment de l'appel au fournisseur (ISO 8601) ; vide : maintenant. |
| `source` | string |  | Application ou fonction qui a appelé, p. ex. importer. |
| `status` | string: `ok`, `error` |  | ok : le fournisseur a répondu ; error : il n'a pas répondu (statut d'erreur, aucune réponse, délai dépassé). |
| `duration_ms` | integer |  | Durée de l'appel, en millisecondes. |
| `request` | string |  | Ce qui a été envoyé au fournisseur (instructions et question), sans la clé. atrion supprime ce qui ressemble à une clé ou à un jeton, garde 50'000 caractères et vide le texte après le nombre de jours défini sous IA › Paramètres. |
| `response` | string |  | Ce que le fournisseur a répondu ; conservé comme request. |
| `error` | string |  | Pourquoi l'appel a échoué ; conservé comme request, 2'000 caractères. |
| `provider_request_id` | string |  | Id que le fournisseur a donné à l'appel (p. ex. chatcmpl-…, msg_…), pour le retrouver chez lui. |
| `record_model` | string |  | Nom technique de l'enregistrement d'atrion concerné par l'appel, p. ex. res.partner. |
| `record_id` | objet |  | Id de cet enregistrement : son UUID ou le numéro d'une entrée d'un registre suisse. |
| `record_label` | string |  | Ce que concernait l'appel, dans les termes du client, p. ex. un enregistrement de l'import qui n'est pas encore dans atrion. |
