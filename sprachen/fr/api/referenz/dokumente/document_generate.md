---
description: "atrion API document_generate (POST /op/document.generate): Génère un document à partir d'un modèle validé et le classe aussitôt en PDF/A, avec sa référence …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate

`POST /api/atrion/v1/op/document.generate`

Génère un document à partir d'un modèle validé et le classe aussitôt en PDF/A, avec sa référence sur la page, son type et les enregistrements auxquels il appartient. Refusé tant qu'un champ n'a pas de valeur ; document_template.preview avec released le montre d'abord. Il ne change plus jamais ensuite.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_generate` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document.generate` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `template` | uuid | oui | Modèle validé ; son type de document et sa mise en page s'appliquent. |
| `record` | string | oui | Id de l'enregistrement pour lequel il est créé : un mandat, un immeuble, un objet ou une partie, selon le modèle. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Par défaut : la langue de la partie ou du mandat. |
| `date` | date |  | Date du document ; par défaut aujourd'hui. |
| `mandate` | uuid |  | Mandat auquel appartient le document d'une partie et dont il porte l'en-tête ; obligatoire pour une partie. |
