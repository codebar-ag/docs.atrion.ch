---
description: "atrion API lease_deposit_release (POST /lease_deposits/{id}/release): Libère une garantie de loyer."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_release

`POST /api/atrion/v1/lease_deposits/{id}/release`

Libère une garantie de loyer. Les parts du locataire et du bailleur totalisent exactement ce qui a été fourni ; rien n'est comptabilisé.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_release` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_deposit.release` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `amount_landlord` | number | oui | Ce que garde le bailleur, en CHF. |
| `amount_tenant` | number | oui | Ce que récupère le locataire, en CHF. |
| `date` | date |  | Jour de la libération ; par défaut aujourd'hui, jamais dans le futur. |
