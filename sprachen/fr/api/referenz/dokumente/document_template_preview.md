---
description: "atrion API document_template_preview (POST /document_templates/{id}/preview): Remplit le texte de travail d'un modèle, aussi d'un brouillon, ou sa version …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_preview

`POST /api/atrion/v1/document_templates/{id}/preview`

Remplit le texte de travail d'un modèle, aussi d'un brouillon, ou sa version validée avec un enregistrement et renvoie le PDF. N'enregistre rien ; document.generate crée et classe un document.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_preview` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document_template.preview` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Date du document, par défaut aujourd'hui : il nomme le bailleur de ce jour. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Par défaut : la langue de la partie, du locataire ou du mandat. |
| `mandate` | uuid |  | Mandat dont il porte l'en-tête ; nécessaire seulement pour un modèle destiné à une partie. |
| `record` | uuid | oui | Id de l'enregistrement qui le remplit : selon le modèle, un mandat, un immeuble, un objet, un bail ou une partie. |
| `released` | boolean |  | True : la version validée au lieu du texte de travail. |
