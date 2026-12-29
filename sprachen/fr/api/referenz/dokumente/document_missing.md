---
description: "atrion API document_missing (POST /op/document.missing): Liste les documents que des enregistrements doivent avoir (document_target) et qui manquent, sont …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_missing

`POST /api/atrion/v1/op/document.missing`

Liste les documents que des enregistrements doivent avoir (document_target) et qui manquent, sont échus, arrivent bientôt à échéance ou ont été demandés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_missing` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document.missing` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `cursor` | string |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `limit` | integer |  | Entrées par page, 200 au maximum. |
| `mandate` | uuid |  | Uniquement ce mandat, avec tous ses enregistrements. |
| `record` | object |  | Uniquement cet enregistrement : un mandat, un immeuble ou un objet. |
| `record.id` | uuid | oui | Id de l'enregistrement. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | oui | Type d'enregistrement. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Uniquement ce statut. |
