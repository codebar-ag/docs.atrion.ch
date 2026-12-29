---
description: "Outils MCP d'atrion pour Qualité des données : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Qualité des données

Exécuter les contrôles des données et lire, reprendre ou écarter leurs constats. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `quality_check_read` | lecture | atrion Administrator | Lit un contrôle des données par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/datenqualitaet/quality_check_read.md)) |
| `quality_check_run` | écriture | atrion Administrator | Exécute un contrôle des données, même désactivé. ([REST](../../api/referenz/datenqualitaet/quality_check_run.md)) |
| `quality_check_search` | lecture | atrion Administrator | Recherche les contrôles des données par filtre, texte libre et tri. ([REST](../../api/referenz/datenqualitaet/quality_check_search.md)) |
| `quality_check_update` | écriture | atrion Administrator | Modifie des champs du contrôle des données. ([REST](../../api/referenz/datenqualitaet/quality_check_update.md)) |
| `quality_finding_apply` | écriture | atrion User | Reprend la proposition d'un constat dont le next_step est apply, par l'opération qu'une personne utiliserait (p. ex. contact.update), et clôt le constat. ([REST](../../api/referenz/datenqualitaet/quality_finding_apply.md)) |
| `quality_finding_ignore` | écriture | atrion User | Écarte un constat actif : il reste hors de la liste ouverte tant qu'une exécution le trouve avec les mêmes faits. ([REST](../../api/referenz/datenqualitaet/quality_finding_ignore.md)) |
| `quality_finding_read` | lecture | atrion User | Lit un constat d'un contrôle des données par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/datenqualitaet/quality_finding_read.md)) |
| `quality_finding_reopen` | écriture | atrion User | Rend de nouveau actif un constat écarté. ([REST](../../api/referenz/datenqualitaet/quality_finding_reopen.md)) |
| `quality_finding_search` | lecture | atrion User | Recherche les constats par filtre, texte libre et tri. ([REST](../../api/referenz/datenqualitaet/quality_finding_search.md)) |
