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
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `record` | object |  | Uniquement cet enregistrement : un mandat, un immeuble ou un objet. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | oui | Type d'enregistrement. |
| `record.id` | string | oui | Id (UUID) de l'enregistrement. |
| `mandate` | uuid |  | Uniquement ce mandat, avec tous ses enregistrements. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Uniquement ce statut. |
| `limit` | integer |  | Nombre d'entrées à renvoyer ; par défaut 50. |
| `offset` | integer |  | Entrées à omettre, pour la page suivante. |
