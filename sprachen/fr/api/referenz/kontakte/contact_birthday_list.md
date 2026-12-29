---
description: "atrion API contact_birthday_list (POST /op/contact.birthday_list): Liste les anniversaires des locataires, propriétaires et membres sur une période, en PDF …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_birthday_list

`POST /api/atrion/v1/op/contact.birthday_list`

Liste les anniversaires des locataires, propriétaires et membres sur une période, en PDF ou CSV, pour les mandats que l'utilisateur voit. Seulement avec le droit aux données personnelles protégées.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_birthday_list` |
| Droit | l10n_ch_person.group_personal_data |
| Type | lecture |
| Opération | `contact.birthday_list` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_from` | date | oui | Premier jour de la période. |
| `date_to` | date | oui | Dernier jour de la période, au plus un an plus tard. |
| `format` | string: `pdf`, `csv` |  | pdf, ou csv avec des points-virgules en UTF-8. |
| `mandate` | uuid |  | Seulement ce mandat ; par défaut tous ceux que l'utilisateur voit. |
| `property` | uuid |  | Seulement cet immeuble. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner ou member : chaque membre d'une communauté qui loue ou possède ; par défaut tous. |
