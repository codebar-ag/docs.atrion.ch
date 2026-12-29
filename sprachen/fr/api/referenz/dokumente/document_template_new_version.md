---
description: "atrion API document_template_new_version (POST /document_templates/{id}/new_version): Commence la version suivante d'un modèle validé avec le même texte, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_new_version

`POST /api/atrion/v1/document_templates/{id}/new_version`

Commence la version suivante d'un modèle validé avec le même texte, comme brouillon ; les documents viennent toujours de la version validée. Un brouillon reste tel quel. document_template.update fait la même chose.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_new_version` |
| Droit | atrion User |
| Type | écriture |
| Opération | `document_template.new_version` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
