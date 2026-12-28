---
description: "atrion API lease_deadlines (POST /op/lease.deadlines): Liste les échéances des baux actifs : le jour pour lequel un bail a été résilié, la fin d'une durée …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deadlines

`POST /api/atrion/v1/op/lease.deadlines`

Liste les échéances des baux actifs : le jour pour lequel un bail a été résilié, la fin d'une durée déterminée et d'une durée minimale. Au plus 500, la prochaine en premier ; total les compte toutes.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deadlines` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.deadlines` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_from` | date |  | Échéances dès ce jour ; par défaut aujourd'hui. |
| `date_until` | date |  | Échéances jusqu'à ce jour. |
| `kinds` | Liste de string: `terminated`, `fixed_end`, `min_end_tenant`, `min_end_landlord` |  | Seulement ces types. |
| `mandate` | uuid |  | Seulement les baux de ce mandat. |
| `property` | uuid |  | Seulement les baux de cet immeuble. |
