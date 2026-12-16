---
description: "atrion API zefix_lookup (POST /op/zefix.lookup): Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_lookup

`POST /api/atrion/v1/op/zefix.lookup`

Les détails d'une entrée ZEFIX par son IDE, avec l'adresse du siège. Utilise l'accès défini dans atrion ; ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `zefix_lookup` |
| Droit | atrion User |
| Type | lecture |
| Opération | `zefix.lookup` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `uid` | string | oui | IDE, CHE-123.456.789. |
