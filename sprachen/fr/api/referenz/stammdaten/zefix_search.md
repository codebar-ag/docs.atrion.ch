---
description: "atrion API zefix_search (POST /op/zefix.search): Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Recherche dans ZEFIX, l'index central des raisons de commerce des registres du commerce suisses, par nom ou IDE. Utilise l'accès défini dans atrion ; ne modifie rien. Pour mettre à jour une entreprise à partir d'une entrée, utiliser contact.update_from_zefix.

| Propriété | Valeur |
|---|---|
| Outil MCP | `zefix_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `zefix.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `active_only` | boolean |  | Uniquement les entrées non supprimées. |
| `query` | string | oui | Nom (au moins trois caractères, le début du nom) ou IDE (CHE-123.456.789). |
