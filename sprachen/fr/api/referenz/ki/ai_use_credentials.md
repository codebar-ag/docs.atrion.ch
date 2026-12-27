---
description: "atrion API ai_use_credentials (POST /op/ai_use.credentials): Donne à un client ce qu'il lui faut pour appeler lui-même le fournisseur d'IA d'une utilisation …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_credentials

`POST /api/atrion/v1/op/ai_use.credentials`

Donne à un client ce qu'il lui faut pour appeler lui-même le fournisseur d'IA d'une utilisation : fournisseur, modèle et clé, scellée pour une clé publique à usage unique du client (HPKE). Uniquement atrion Administrator, uniquement par REST avec une clé autorisée à écrire ; chaque appel est journalisé. Une utilisation qui n'est pas prête renvoie ai-not-configured avec not_ready_reason comme reason et ce qu'il faut faire comme detail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_use_credentials` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai_use.credentials` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string | oui | Code de l'utilisation, p. ex. import_assist. |
| `recipient_key` | string | oui | Clé publique X25519 (32 octets, Base64url) que le client a créée pour cette seule requête. |
