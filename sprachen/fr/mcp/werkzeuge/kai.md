---
description: "Outils MCP d'atrion pour Kai : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Interroger Kai et chercher dans le savoir sur la gérance immobilière suisse, avec les sources. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `kai_ask` | écriture | atrion_kai.group_kai | Interroge Kai, l'expert de la gérance immobilière suisse. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_search` | lecture | atrion_kai.group_kai | Trouve des passages sur la gérance immobilière suisse dans le savoir de Kai : lois, arrêts, autorités, manuels et articles sur le bail, la propriété par étages, l'administration, la construction et l'évaluation. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lecture | atrion_kai.group_kai | Montre une source de Kai : son origine, sa date, ce qui a changé dans la loi depuis et de courtes citations de ses passages. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lecture | atrion_kai.group_kai | Liste les sources du savoir de Kai avec leur type, leur thème et leur date, les plus récentes d'abord, et leur nombre par type et par thème. ([REST](../../api/referenz/kai/kai_sources.md)) |
