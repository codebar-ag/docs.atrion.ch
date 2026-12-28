---
description: "atrion API target_rent_create (POST /target_rents): Crée un loyer théorique."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_create

`POST /api/atrion/v1/target_rents`

Crée un loyer théorique. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `target_rent.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `components` | Liste de object | oui | La liste complète des composantes, chacune une fois. |
| `date_end` | date |  | Dernier jour ; null tant qu'il est ouvert. |
| `date_start` | date |  | Premier jour ; par défaut aujourd'hui. Le loyer théorique ouvert de l'objet se termine la veille. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `note` | string |  | Remarque. |
| `unit` | Valeur : id ou code | oui | Objet : son id. |
