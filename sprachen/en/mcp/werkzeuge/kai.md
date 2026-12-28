---
description: "atrion MCP tools for Kai: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Ask Kai and search the knowledge of Swiss real estate management, with sources. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `kai_ask` | writing | atrion_kai.group_kai | Asks Kai, the expert for Swiss real estate management. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_search` | reading | atrion_kai.group_kai | Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, textbooks and articles on tenancy, condominium, administration, construction and valuation. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | reading | atrion_kai.group_kai | Shows one source of Kai: where it is from, its date, what changed in the law since and short quotes of its passages. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | reading | atrion_kai.group_kai | Lists the sources in the knowledge of Kai with their kind, topic and date, the newest first, and how many there are of each kind and topic. ([REST](../../api/referenz/kai/kai_sources.md)) |
