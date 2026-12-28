---
description: "Tous les types d'erreur de l'API REST d'atrion avec le statut HTTP, la cause et ce que votre programme peut faire."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Erreurs

Chaque erreur de l'API REST indique dans le champ `type` l'adresse d'une de ces pages. Votre programme distingue les erreurs de préférence par `type`, pas par le texte.

Les erreurs arrivent en `application/problem+json` (RFC 9457). `instance` est le numéro de la requête : il mène à l'entrée dans l'audit. Les outils MCP signalent les mêmes types.

| Type | Statut | Signification |
|---|---|---|
| [`bad-request`](bad-request.md) | 400 | Le corps de la requête n'est pas du JSON valide. |
| [`unauthorized`](unauthorized.md) | 401 | Le jeton d'accès manque, n'est pas valide ou a expiré. |
| [`forbidden`](forbidden.md) | 403 | L'utilisateur ou le client n'a pas le droit d'exécuter cette opération. |
| [`insufficient-scope`](insufficient-scope.md) | 403 | Le jeton est valable, mais pas pour cette interface. |
| [`not-found`](not-found.md) | 404 | L'enregistrement n'existe pas, ou vous n'avez pas le droit de le voir. |
| [`unknown-operation`](unknown-operation.md) | 404 | Ce chemin, cette opération ou cette version n'existe pas. |
| [`method-not-allowed`](method-not-allowed.md) | 405 | Le chemin existe, mais pas avec cette méthode HTTP. |
| [`conflict`](conflict.md) | 409 | La requête contredit un enregistrement qui existe déjà. |
| [`idempotency-conflict`](idempotency-conflict.md) | 409 | Le même `Idempotency-Key` est déjà arrivé avec une autre entrée. |
| [`possible-duplicate`](possible-duplicate.md) | 409 | Il existe déjà un contact ou une partie qui pourrait être la même. |
| [`ai-not-configured`](ai-not-configured.md) | 409 | L'utilisation de l'IA n'est pas prête dans atrion. |
| [`too-large`](too-large.md) | 413 | Le corps de la requête est plus grand que ce que le serveur accepte. |
| [`invalid-input`](invalid-input.md) | 422 | Un ou plusieurs champs ne correspondent pas au schéma de l'opération. |
| [`rule-violation`](rule-violation.md) | 422 | L'entrée est bien formée, mais une règle d'atrion ne l'autorise pas. |
| [`unresolved-reference`](unresolved-reference.md) | 422 | Un `$ref` dans l'appel groupé ne pointe sur rien. |
| [`rate-limited`](rate-limited.md) | 429 | Une limite de requêtes sur une période est atteinte. |
| [`internal`](internal.md) | 500 | Quelque chose d'inattendu s'est produit dans atrion. |
| [`ai-unavailable`](ai-unavailable.md) | 502 | Le fournisseur d'IA est configuré, mais ne répond pas pour le moment. |
| [`ai-no-answer`](ai-no-answer.md) | 502 | Le fournisseur d'IA a répondu, mais la réponse est inutilisable. |
