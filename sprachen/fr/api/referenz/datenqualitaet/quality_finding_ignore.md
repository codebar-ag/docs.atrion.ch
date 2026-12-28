---
description: "atrion API quality_finding_ignore (POST /quality_findings/{id}/ignore): Écarte un constat actif : il reste hors de la liste ouverte, même si une exécution …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_ignore

`POST /api/atrion/v1/quality_findings/{id}/ignore`

Écarte un constat actif : il reste hors de la liste ouverte, même si une exécution ultérieure le retrouve. Pour une proposition du RegBL, l'identifiant reste manquant jusqu'à une nouvelle recherche du bâtiment ou de l'objet.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_finding_ignore` |
| Droit | atrion User |
| Type | écriture |
| Opération | `quality_finding.ignore` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |
