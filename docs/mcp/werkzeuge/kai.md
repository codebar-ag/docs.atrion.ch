---
description: "MCP-Werkzeuge von atrion für Kai: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Kai fragen und im Fachwissen zur Schweizer Immobilienbewirtschaftung suchen, mit Quellen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `kai_ask` | schreibend | atrion_kai.group_kai | Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_search` | lesend | atrion_kai.group_kai | Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, Lehrbücher und Artikel zu Miete, Stockwerkeigentum, Verwaltung, Bau und Bewertung. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lesend | atrion_kai.group_kai | Zeigt eine Quelle von Kai: woher sie stammt, ihr Datum, was sich seither im Gesetz geändert hat, und kurze Zitate ihrer Textstellen. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lesend | atrion_kai.group_kai | Listet die Quellen im Fachwissen von Kai mit Art, Thema und Datum auf, die neusten zuerst, und wie viele es je Art und Thema gibt. ([REST](../../api/referenz/kai/kai_sources.md)) |
