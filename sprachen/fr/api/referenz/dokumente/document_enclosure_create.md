---
description: "atrion API document_enclosure_create (POST /document_enclosures): Crée une annexe."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_create

`POST /api/atrion/v1/document_enclosures`

Crée une annexe. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_enclosure_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document_enclosure.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string |  | Le PDF en base64, sans protection par mot de passe. La gérance a le droit de l'utiliser ; atrion ne fournit pas de textes de tiers. |
| `edition` | string | oui | Édition telle que le document l'indique, p. ex. 2026. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Seulement pour les textes dans cette langue ; null : pour tous. |
| `name` | string | oui | Titre tel que le document l'indique, p. ex. Allgemeine Bedingungen. |
