---
description: "atrion API contact_address_list (POST /op/contact.address_list): Liste les locataires, propriétaires et membres avec le bloc d'adresse d'une lettre (Poste …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_address_list

`POST /api/atrion/v1/op/contact.address_list`

Liste les locataires, propriétaires et membres avec le bloc d'adresse d'une lettre (Poste suisse), en PDF ou CSV, pour les mandats que l'utilisateur voit.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_address_list` |
| Droit | atrion User |
| Type | lecture |
| Opération | `contact.address_list` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Jour où les rôles et les adresses sont valables ; par défaut aujourd'hui. |
| `format` | string: `pdf`, `csv` |  | pdf, ou csv avec des points-virgules en UTF-8. |
| `mandate` | uuid |  | Seulement ce mandat ; par défaut tous ceux que l'utilisateur voit. |
| `property` | uuid |  | Seulement cet immeuble. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner ou member : chaque membre d'une communauté qui loue ou possède ; par défaut tous. |
