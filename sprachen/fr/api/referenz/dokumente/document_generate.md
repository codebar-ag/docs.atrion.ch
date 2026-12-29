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
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Date du document ; par défaut aujourd'hui. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Par défaut : la langue de la partie, du locataire ou du mandat. |
| `mandate` | uuid |  | Mandat auquel appartient le document d'une partie et dont il porte l'en-tête ; obligatoire pour une partie. Tout autre enregistrement a son propre mandat, un autre est refusé. |
| `record` | uuid | oui | Id de l'enregistrement pour lequel il est créé : selon le modèle, un mandat, un immeuble, un objet, un bail ou une partie. |
| `template` | uuid | oui | Modèle validé ; son type de document et sa mise en page s'appliquent. |
