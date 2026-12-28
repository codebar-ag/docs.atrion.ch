---
description: "atrion API contact_merge (POST /contacts/{id}/merge): Fusionne des doublons en un seul contact avec la fusion d'Odoo : affiliations, adresses, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_merge

`POST /api/atrion/v1/contacts/{id}/merge`

Fusionne des doublons en un seul contact avec la fusion d'Odoo : affiliations, adresses, communications, comptes bancaires, mandats et historique passent au contact qui reste, les doublons sont supprimés. Leurs numéros et clés d'import restent avec lui, afin qu'un import ultérieur ne les recrée pas. Refusé tant que deux d'entre eux sont membres de la même partie en même temps. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `contact_merge` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `contact.merge` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `merge_ids` | Liste de uuid | oui | Ids des doublons fusionnés dans celui-ci, un ou deux. Ils sont ensuite supprimés. |
