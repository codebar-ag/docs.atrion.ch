---
description: "atrion API document_enclosure_update (PATCH /document_enclosures/{id}): Modifie des champs de l'annexe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_update

`PATCH /api/atrion/v1/document_enclosures/{id}`

Modifie des champs de l'annexe. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_enclosure_update` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document_enclosure.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string |  | Le PDF en base64, sans protection par mot de passe. La gérance a le droit de l'utiliser ; atrion ne fournit pas de textes de tiers. |
| `edition` | string |  | Édition telle que le document l'indique, p. ex. 2026. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Seulement pour les textes dans cette langue ; null : pour tous. |
| `name` | string |  | Titre tel que le document l'indique, p. ex. Allgemeine Bedingungen. |
