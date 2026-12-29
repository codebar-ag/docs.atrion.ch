---
description: "atrion API party_find_duplicates (POST /op/party.find_duplicates): Trouve les doublons possibles avant la création : contacts par nom normalisé avec NPA, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_find_duplicates

`POST /api/atrion/v1/op/party.find_duplicates`

Trouve les doublons possibles avant la création : contacts par nom normalisé avec NPA, date de naissance ou IDE, et communautés ayant les mêmes membres.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_find_duplicates` |
| Droit | atrion User |
| Type | lecture |
| Opération | `party.find_duplicates` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `business_uid` | string |  | IDE, affine la comparaison des noms. |
| `date_of_birth` | date |  | Date de naissance, affine la comparaison des noms. |
| `member_ids` | Liste de Valeur : id ou code |  | Ids de contacts : trouve les communautés ayant exactement ces membres actuels. |
| `name` | string |  | Nom d'une personne ou d'une entreprise. |
| `zip` | string |  | NPA, affine la comparaison des noms. |
