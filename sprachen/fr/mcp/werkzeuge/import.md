---
description: "Outils MCP d'atrion pour Import : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

L'import d'une instance avec début et fin, et des appels groupés jusqu'à 500 opérations, par exemple pour la reprise depuis un ancien système, aussi à titre d'essai. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `import_run_current` | lecture | atrion Administrator | Si cette instance a déjà été remplie par un import, et par lequel. ([REST](../../api/referenz/import/import_run_current.md)) |
| `import_run_finish` | écriture | atrion Administrator | Termine l'import après son dernier enregistrement, avec le nombre d'enregistrements créés. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lecture | atrion Administrator | Lit un import par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_search` | lecture | atrion Administrator | Recherche les exécutions d'import par filtre, texte libre et tri. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | écriture | atrion Administrator | Annonce l'import de cette instance avant son premier enregistrement. ([REST](../../api/referenz/import/import_run_start.md)) |
