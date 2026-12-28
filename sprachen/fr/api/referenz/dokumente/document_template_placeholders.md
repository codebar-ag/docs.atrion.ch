---
description: "atrion API document_template_placeholders (POST /op/document_template.placeholders): Liste les champs qu'un modèle pour un type d'enregistrement peut utiliser."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_placeholders

`POST /api/atrion/v1/op/document_template.placeholders`

Liste les champs qu'un modèle pour un type d'enregistrement peut utiliser.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_placeholders` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document_template.placeholders` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` | oui | Type d'enregistrement auquel le modèle est destiné. |
