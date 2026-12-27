---
description: "atrion API lease_rent_roll (POST /op/lease.rent_roll): L'état locatif à une date de référence : chaque objet avec sa partie locataire, les loyers, l'écart …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_rent_roll

`POST /api/atrion/v1/op/lease.rent_roll`

L'état locatif à une date de référence : chaque objet avec sa partie locataire, les loyers, l'écart au loyer théorique et le taux de référence, ou pourquoi et depuis quand il est vacant, avec les totaux. Répond à qui habite un objet et depuis quand (text: 12/101), et à ce que rapporte un immeuble ou un mandat.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_rent_roll` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.rent_roll` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `at` | date |  | Date de référence, aussi dans le passé ou le futur ; par défaut aujourd'hui. |
| `mandate` | uuid |  | Seulement les objets de ce mandat. |
| `property` | uuid |  | Seulement les objets de cet immeuble. |
| `unit` | uuid |  | Seulement cet objet. |
| `text` | string |  | Seulement les objets dont le numéro ou le locataire contient ce texte, p. ex. 12/101. |
| `state` | string: `let`, `notice`, `vacant` |  | Seulement les objets avec ce statut à la date de référence. |
| `limit` | integer |  | Nombre d'objets à renvoyer ; par défaut 50. |
| `offset` | integer |  | Objets à sauter, pour la page suivante. |
