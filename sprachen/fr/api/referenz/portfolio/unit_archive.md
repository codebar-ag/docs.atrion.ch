---
description: "atrion API unit_archive (POST /units/{id}/archive): Archive un objet à partir d'un jour avec un motif : son occupation se termine la veille et son statut …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Archive un objet à partir d'un jour avec un motif : son occupation se termine la veille et son statut est terminé. Rien n'est supprimé. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `unit.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | Premier jour où l'objet n'existe plus, aujourd'hui ou avant ; par défaut aujourd'hui. Son occupation se termine la veille. |
| `reason` | string | oui | Pourquoi, p. ex. réuni avec 12/102. |
| `successors` | Liste de uuid |  | Objets du même immeuble qui le remplacent : l'objet auquel il a été réuni, ou les objets en lesquels il a été divisé. |
