---
description: "atrion API lease_rent_roll (POST /op/lease.rent_roll): L'état locatif à une date de référence : chaque objet avec son locataire, les loyers, l'écart au …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_rent_roll

`POST /api/atrion/v1/op/lease.rent_roll`

L'état locatif à une date de référence : chaque objet avec son locataire, les loyers, l'écart au loyer théorique et le taux de référence, ou pourquoi et depuis quand il est vacant, avec les totaux. Répond à qui habite un objet et depuis quand (text: 12/101), et à ce que rapporte un immeuble ou un mandat.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_rent_roll` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.rent_roll` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `at` | date |  | Date de référence, aussi dans le passé ou le futur ; par défaut aujourd'hui. |
| `cursor` | string |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `limit` | integer |  | Entrées par page, 200 au maximum. |
| `mandate` | uuid |  | Seulement les objets de ce mandat. |
| `property` | uuid |  | Seulement les objets de cet immeuble. |
| `state` | string: `let`, `notice`, `vacant`, `owner_occupied`, `own_use` |  | Seulement les objets avec ce statut à la date de référence. |
| `text` | string |  | Seulement les objets dont le numéro ou le locataire contient ce texte, p. ex. 12/101. |
| `unit` | uuid |  | Seulement cet objet. |
