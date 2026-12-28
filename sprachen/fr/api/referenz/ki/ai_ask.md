---
description: "atrion API ai_ask (POST /ai/ask): Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Pose une question au fournisseur d'IA qu'atrion a pour une utilisation et renvoie la réponse. atrion appelle lui-même le fournisseur, aucun client n'a donc besoin d'une clé. Le modèle n'a pas d'outils et ne modifie rien. Données personnelles uniquement pour une utilisation autorisée à les envoyer. Compte dans les appels par jour de l'utilisation et figure dans la consommation de jetons, sans question ni réponse. Uniquement atrion Administrator avec une clé autorisée à écrire. La réponse peut prendre deux minutes. Une utilisation qui n'est pas prête renvoie ai-not-configured avec not_ready_reason comme reason et ce qu'il faut faire comme detail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_ask` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ai.ask` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, la requête est exécutée à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `prompt` | string | oui | La question avec tout ce qui la concerne. Elle est transmise telle quelle au fournisseur. |
| `purpose` | string | oui | Quel assistant demande : le code d'une utilisation de l'IA (ai_use.search), p. ex. import_assist ou general. Plusieurs assistants d'une même utilisation se nomment après un deux-points, p. ex. import_assist:chat ; la consommation de jetons l'affiche. |
| `schema` | objet |  | Schéma JSON (un objet) de la réponse voulue ; la réponse se trouve alors dans data. Chaque objet doit avoir additionalProperties false et toutes ses propriétés sous required. Sans schéma, la réponse est du texte libre. |
| `system` | string | oui | Instructions pour le modèle : qui il est, ce qu'il doit faire et ne pas faire. |
