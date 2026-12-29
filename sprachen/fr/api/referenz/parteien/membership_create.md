---
description: "atrion API membership_create (POST /memberships): Crée une affiliation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_create

`POST /api/atrion/v1/memberships`

Crée une affiliation. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `membership.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | Valeur : id ou code | oui | Membre |
| `date_start` | date |  | Membre depuis ; par défaut aujourd'hui, null : personne ne sait depuis quand. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `party` | Valeur : id ou code | oui | Partie |
| `role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rôle : id ou code de atrion.master.membership.role ; par défaut member. |
| `share` | object ou null |  | Part sous forme de fraction comme au registre foncier, p. ex. 1/3 ou 50/1000 ; au plus le tout, 1/1. |
