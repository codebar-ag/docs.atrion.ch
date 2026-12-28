---
description: "atrion API relation_create (POST /relations): Crée une relation."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_create

`POST /api/atrion/v1/relations`

Crée une relation. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `relation_create` |
| Droit | atrion User |
| Type | écriture |
| Opération | `relation.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `contact` | Valeur : id ou code | oui | Le contact représenté, p. ex. la personne sous curatelle : son id. |
| `correspondence_to` | string: `person`, `representative`, `both` |  | Qui reçoit le courrier du contact : person, representative ou both ; par défaut selon le type. |
| `date_start` | date |  | Depuis ; par défaut aujourd'hui. |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `note` | string |  | Note |
| `reference` | string |  | Fondement, p. ex. décision de l'APEA du 12.02.2027 ou procuration du 10.05.2024. |
| `related_contact` | Valeur : id ou code | oui | Le représentant, p. ex. le curateur : son id. |
| `relation_type` | Valeur : id ou code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) | oui | Type : id ou code de atrion.master.relation.type, p. ex. deputy. |
| `scope` | string: `post`, `legal` |  | post (courrier seulement) ou legal (représente juridiquement) ; par défaut selon le type. À titre d'information seulement. |
