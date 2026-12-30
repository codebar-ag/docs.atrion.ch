---
description: "atrion API inbox_settings (POST /op/inbox.settings): Affiche l'adresse e-mail de l'entrée et de qui elle accepte les e-mails."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_settings

`POST /api/atrion/v1/op/inbox.settings`

Affiche l'adresse e-mail de l'entrée et de qui elle accepte les e-mails. Uniquement la personne qui administre les paramètres d'Odoo.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_settings` |
| Droit | base.group_system |
| Type | lecture |
| Opération | `inbox.settings` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
