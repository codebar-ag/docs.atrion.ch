---
description: "atrion API kai_configuration (POST /op/kai.configuration): Affiche la configuration de Kai : son modèle, qui peut poser des questions, quel droit …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configuration

`POST /api/atrion/v1/op/kai.configuration`

Affiche la configuration de Kai : son modèle, qui peut poser des questions, quel droit s'applique, ce que Kai peut lire et l'état de son fichier de connaissances. Seulement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `kai_configuration` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `kai.configuration` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
