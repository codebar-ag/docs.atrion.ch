---
description: "atrion API lease_preview_initial_form (POST /leases/{id}/preview_initial_form): Remplit la formule officielle de loyer initial d'un bail et renvoie le PDF …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_preview_initial_form

`POST /api/atrion/v1/leases/{id}/preview_initial_form`

Remplit la formule officielle de loyer initial d'un bail et renvoie le PDF ou tout ce qui manque. N'enregistre rien ; lease.file_initial_form la classe.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_preview_initial_form` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.preview_initial_form` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Langue de la formule lorsque le canton en a plusieurs ; par défaut la première. |
