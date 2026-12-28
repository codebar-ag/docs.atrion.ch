---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Modifie des champs de la gérance."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Modifie des champs de la gérance. Les champs omis restent inchangés.

| Propriété | Valeur |
|---|---|
| Outil MCP | `management_unit_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `management_unit.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `address_contact` | Valeur : id ou code |  | Adresse et expéditeur des lettres de cette gérance. |
| `code` | string |  | Clé technique fixe ; sans elle, la gérance reçoit le prochain numéro libre (valeur de départ dans les paramètres). |
| `import_internal_key` | string |  | Clé de l'enregistrement dans l'ancien système, p. ex. son ID de base de données ou son UUID. |
| `import_reference` | string |  | Numéro visible dans l'ancien système. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Ancien système à partir duquel cet enregistrement a été importé. |
| `letterhead_color` | string |  | Couleur du nom et des titres, p. ex. #0B1F3A. |
| `letterhead_font` | string: `outfit`, `open_sans`, `roboto` |  | Police |
| `letterhead_footer` | string |  | En bas de chaque page ; la ligne d'expéditeur si le champ est vide. |
| `letterhead_line_color` | string |  | Couleur des lignes dans les tableaux et au-dessus du pied de page, p. ex. #C3CFDB. |
| `letterhead_logo` | string |  | Le fichier image (PNG, JPEG ou SVG) en base64 ; null supprime le logo. |
| `letterhead_place` | string |  | Devant la date ; la localité de la gérance si le champ est vide. |
| `letterhead_sender` | string |  | Les lignes en haut à droite des documents ; l'adresse de la gérance si le champ est vide. |
| `letterhead_sender_line` | string |  | Une ligne au-dessus du destinataire dans la fenêtre d'adresse ; nom et adresse de la gérance si le champ est vide. |
| `letterhead_window` | string: `right`, `left` |  | Côté de la fenêtre des enveloppes ; SN 010130 autorise les deux. |
| `name` | string |  | Nom |
| `sequence` | integer |  | Séquence |
| `teams` | Liste de Valeur : id ou code |  | Les équipes qui travaillent pour cette gérance ; leurs membres voient ses mandats. |
