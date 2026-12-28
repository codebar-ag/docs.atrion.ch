---
description: "atrion API lease_file_initial_form (POST /leases/{id}/file_initial_form): Remplit la formule officielle de loyer initial (art. 270 al. 2 CO) valable au jour …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_file_initial_form

`POST /api/atrion/v1/leases/{id}/file_initial_form`

Remplit la formule officielle de loyer initial (art. 270 al. 2 CO) valable au jour de la signature et la classe auprès du bail et de ses locataires. Refusé avec tout ce qui manque, jamais rempli en partie. Elle doit encore être signée et remise (lease.hand_over_initial_form).

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_file_initial_form` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease.file_initial_form` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Langue de la formule lorsque le canton en a plusieurs ; par défaut la première. |
