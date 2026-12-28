---
description: "atrion API inbox_entry_create (POST /inbox_entries): Crée une entrée de l'application Entrée."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_create

`POST /api/atrion/v1/inbox_entries`

Crée une entrée de l'application Entrée. Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_create` |
| Droit | atrion_inbox.group_inbox |
| Type | écriture |
| Opération | `inbox_entry.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
| `dry_run` | requête |  | Vérifier seulement : tout exécuter, ne rien enregistrer, renvoyer {valid, errors} avec toutes les erreurs. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `content` | string | oui | Le fichier en base64. |
| `name` | string |  | Nom du fichier avec son extension. Lors d'une modification, null laisse atrion former à nouveau le nom. |
