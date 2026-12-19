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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `items` | Liste de object | oui | Les adresses, 500 au maximum. |
