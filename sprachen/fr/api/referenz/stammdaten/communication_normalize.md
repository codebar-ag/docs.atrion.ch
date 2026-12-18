---
description: "atrion API communication_normalize (POST /op/communication.normalize): Formate et vérifie les numéros de téléphone et les adresses e-mail exactement comme …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# communication_normalize

`POST /api/atrion/v1/op/communication.normalize`

Formate et vérifie les numéros de téléphone et les adresses e-mail exactement comme atrion le fait lorsqu'un contact les enregistre : les numéros en E.164 selon le pays, les adresses e-mail en minuscules. Ne modifie rien.

| Propriété | Valeur |
|---|---|
| Outil MCP | `communication_normalize` |
| Droit | atrion User |
| Type | lecture |
| Opération | `communication.normalize` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `items` | Liste de object | oui | Les valeurs, 500 au maximum. |
