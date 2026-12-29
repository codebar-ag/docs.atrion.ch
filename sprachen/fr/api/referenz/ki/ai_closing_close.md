---
description: "atrion API ai_closing_close (POST /op/ai_closing.close): Clôture un mois : fixe définitivement son utilisation de l'IA et ses coûts pour la facture."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_close

`POST /api/atrion/v1/op/ai_closing.close`

Clôture un mois : fixe définitivement son utilisation de l'IA et ses coûts pour la facture. Refusé tant qu'un appel du mois n'a pas de prix ; un appel journalisé seulement après compte dans le prochain mois ouvert. Uniquement un administrateur système.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_closing_close` |
| Droit | base.group_system |
| Type | écriture |
| Opération | `ai_closing.close` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `month` | date | oui | Premier jour du mois à clôturer ; le mois est terminé. |
