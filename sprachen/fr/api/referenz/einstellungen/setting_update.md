---
description: "atrion API setting_update (PATCH /settings/{id}): Modifie des champs d'un paramètre."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_update

`PATCH /api/atrion/v1/settings/{id}`

Modifie des champs d'un paramètre. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `setting_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `setting.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `mandate` | uuid |  | Définit la valeur propre de ce mandat au lieu de la valeur de l'instance. |
| `value` | objet | oui | La nouvelle valeur : true ou false, un nombre ou un texte, selon le type du paramètre. Un texte vide n'est pas une valeur : la valeur par défaut s'applique. |
