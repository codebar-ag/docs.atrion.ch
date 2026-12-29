---
description: "atrion API batch (POST /batch): Exécuter jusqu'à 500 opérations"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Les entrées s'exécutent dans l'ordre, chacune dans son propre savepoint : une entrée en échec n'arrête pas les autres. Un résultat par entrée. Une limite de requêtes compte le lot une seule fois. Avec une Idempotency-Key, le même lot peut être renvoyé : les entrées réussies ne s'exécutent pas deux fois, leurs résultats reviennent ; celles qui ont échoué sont réessayées, et ce qui ne fait que lire est relu.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | selon l'opération |
| Type | – |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `dry_run_session` | string |  | Uniquement avec dry_run : la même clé dans chaque lot d'un même essai. Un lot ultérieur reconnaît alors comme doublons les contacts qu'un lot précédent aurait créés. |
| `entries` | Liste de object | oui |  |
