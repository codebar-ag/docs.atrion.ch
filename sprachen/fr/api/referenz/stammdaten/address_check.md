---
description: "atrion API address_check (POST /op/address.check): Vérifie des adresses dans le répertoire des rues de la Poste : NPA, rue et numéro, en tolérant les …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_check

`POST /api/atrion/v1/op/address.check`

Vérifie des adresses dans le répertoire des rues de la Poste : NPA, rue et numéro, en tolérant les abréviations (Str., St.), les accents et les petites fautes de frappe, avec l'orthographe de la Poste. Ne modifie rien. Refusé (rule-violation) tant que le répertoire des rues de la Poste n'est pas chargé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `address_check` |
| Droit | atrion User |
| Type | lecture |
| Opération | `address.check` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `items` | Liste de object | oui | Les adresses, 500 au maximum. |
