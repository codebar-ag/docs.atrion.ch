---
description: "Outils MCP d'atrion pour Paramètres : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Paramètres

Lire, modifier et réinitialiser les paramètres d'atrion, aussi pour un seul mandat. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `setting_read` | lecture | atrion Administrator | Lit un paramètre par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/einstellungen/setting_read.md)) |
| `setting_reset` | écriture | atrion Administrator | Rétablit la valeur par défaut d'un paramètre ou, avec mandate, supprime la valeur propre de ce mandat. ([REST](../../api/referenz/einstellungen/setting_reset.md)) |
| `setting_search` | lecture | atrion Administrator | Recherche les paramètres par filtre, texte libre et tri. ([REST](../../api/referenz/einstellungen/setting_search.md)) |
| `setting_update` | écriture | atrion Administrator | Modifie des champs d'un paramètre. ([REST](../../api/referenz/einstellungen/setting_update.md)) |
