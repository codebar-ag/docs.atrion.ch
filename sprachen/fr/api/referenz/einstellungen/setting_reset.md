---
description: "atrion API setting_reset (POST /settings/{id}/reset): Rétablit la valeur par défaut d'un paramètre ou, avec mandate, supprime la valeur propre de ce mandat."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_reset

`POST /api/atrion/v1/settings/{id}/reset`

Rétablit la valeur par défaut d'un paramètre ou, avec mandate, supprime la valeur propre de ce mandat. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `setting_reset` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `setting.reset` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `mandate` | uuid |  | Supprime la valeur propre de ce mandat ; la valeur de l'instance s'applique à nouveau. |
