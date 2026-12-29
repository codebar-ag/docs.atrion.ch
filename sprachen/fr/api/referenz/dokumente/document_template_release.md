---
description: "atrion API document_template_release (POST /document_templates/{id}/release): Valide le texte de travail d'un modèle : dès maintenant, les documents en sont …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_release

`POST /api/atrion/v1/document_templates/{id}/release`

Valide le texte de travail d'un modèle : dès maintenant, les documents en sont créés. Une version validée ne change jamais ; document_template.update commence la suivante. Refusé tant que le texte contient un champ inconnu.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_release` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `document_template.release` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
