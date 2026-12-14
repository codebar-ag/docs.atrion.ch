---
description: "MCP-Werkzeuge von atrion für Stammdaten: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Stammdaten

Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `master_data_lists` | lesend | atrion User | Gibt alle Stammdatenlisten von atrion auf einmal zurück: je Liste ihre Werte mit Id, Code, Bezeichnungen auf Deutsch, Französisch, Italienisch und Englisch, Position und Aktiv-Kennzeichen. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `master_industry_archive` | schreibend | atrion Administrator | Archiviert eine Branche oder einen Beruf. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | schreibend | atrion Administrator | Legt eine Branche oder einen Beruf an. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lesend | atrion User | Liest eine Branche oder einen Beruf über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lesend | atrion User | Sucht Branchen und Berufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | schreibend | atrion Administrator | Ändert Felder der Branche oder des Berufs. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
