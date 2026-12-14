---
description: "atrion API batch (POST /batch): Exécuter jusqu'à 500 opérations"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Les entrées s'exécutent dans l'ordre, chacune dans son propre savepoint : une entrée en échec n'arrête pas les autres. Un résultat par entrée. Une limite de requêtes compte le lot une seule fois.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | selon l'opération |
| Type | – |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `entries` | Liste de object | oui |  |
| `import_run` | integer |  | Id d'une exécution d'import en cours : chaque entrée en fait partie. Comme l'en-tête atrion-Import-Run. |
