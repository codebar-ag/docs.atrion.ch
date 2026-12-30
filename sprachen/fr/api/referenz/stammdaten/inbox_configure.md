---
description: "atrion API inbox_configure (POST /op/inbox.configure): Modifie l'adresse e-mail de l'entrée et de qui elle accepte les e-mails."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_configure

`POST /api/atrion/v1/op/inbox.configure`

Modifie l'adresse e-mail de l'entrée et de qui elle accepte les e-mails. Ce qui manque reste inchangé. Uniquement la personne qui administre les paramètres d'Odoo.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_configure` |
| Droit | base.group_system |
| Type | écriture |
| Opération | `inbox.configure` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `accept` | string: `everyone`, `partners`, `employees` |  | De qui elle accepte les e-mails ; «employees» seulement avec l'app Employés d'Odoo. |
| `address` | string ou null |  | La partie avant le @, p. ex. documents ; null : l'entrée n'accepte aucun e-mail. |
