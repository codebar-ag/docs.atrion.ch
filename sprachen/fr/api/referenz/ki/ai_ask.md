---
description: "atrion API ai_ask (POST /ai/ask): Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse. atrion appelle lui-même le fournisseur, aucun client n'a donc besoin d'une clé. Le modèle n'a pas d'outils et ne modifie rien. Données personnelles uniquement pour une utilisation autorisée à les envoyer. Compte dans les limites journalières de l'utilisation. Elle figure dans la consommation de tokens, avec la question et la réponse uniquement pour keep_content. Uniquement atrion Administrator avec une clé autorisée à écrire. La réponse peut prendre jusqu'à deux minutes. Sans réponse, l'erreur porte un motif : too_large (la question ou sa réponse est trop longue pour le modèle : demander moins à la fois), quota (les limites journalières de l'utilisation ou le crédit chez le fournisseur sont épuisés), busy (le fournisseur est surchargé), declined (le modèle ou son filtre de contenu refuse la question), unavailable (le fournisseur est injoignable, en erreur ou refuse la clé : réessayer plus tard). retry_after indique dans combien de secondes redemander, si c'est connu : ce que le fournisseur indique, ou le temps jusqu'à minuit en Suisse pour les limites journalières. Sans motif : la réponse est arrivée, mais elle est inutilisable. Une utilisation qui n'est pas prête renvoie ai-not-configured avec not_ready_reason comme reason et ce qu'il faut faire comme detail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_ask` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai.ask` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `keep_content` | boolean |  | Conserver la question et la réponse dans la consommation de tokens, sans clés, pendant les jours fixés sous atrion › Paramètres ; ce paramètre peut aussi prévoir que seuls les nombres sont conservés. Par défaut, seuls les nombres sont conservés. |
| `prompt` | string | oui | La question avec tout ce qui la concerne. Elle est transmise telle quelle au fournisseur. |
| `purpose` | string | oui | Quel assistant demande : le code d'une utilisation de l'IA (ai_use.search), p. ex. import_assist ou general. Plusieurs assistants d'une même utilisation se nomment après un deux-points, p. ex. import_assist:chat ; la consommation de jetons l'affiche. |
| `record_label` | string |  | L'objet de la question selon le client, p. ex. un enregistrement d'un import qui n'est pas encore dans atrion. La consommation de tokens l'affiche pendant les mêmes jours. |
| `schema` | objet |  | Schéma JSON (un objet) de la réponse voulue ; la réponse se trouve alors dans data. Chaque objet doit avoir additionalProperties false et toutes ses propriétés sous required. Sans schéma, la réponse est du texte libre. |
| `system` | string | oui | Instructions pour le modèle : qui il est, ce qu'il doit faire et ne pas faire. |
