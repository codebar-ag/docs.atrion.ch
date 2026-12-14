---
description: "atrion API data_reset (POST /op/data.reset): Supprime toutes les données métier d'atrion avant la mise en service : affiliations, mandats avec leur société, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_reset

`POST /api/atrion/v1/op/data.reset`

Supprime toutes les données métier d'atrion avant la mise en service : affiliations, mandats avec leur société, parties, contacts avec adresses, communications et comptes bancaires, ainsi que les gérances et branches apportées par l'import. La numérotation recommence. Les utilisateurs, les paramètres, les clients API, les contacts Odoo et l'audit restent. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `data_reset` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `data.reset` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `database` | string | oui | Nom de la base de données, pour confirmer qu'il s'agit du bon atrion. |
