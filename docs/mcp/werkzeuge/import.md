---
description: "MCP-Werkzeuge von atrion für Import: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Der Import einer Instanz mit Anfang und Ende und Sammelaufrufe mit bis zu 500 Operationen, zum Beispiel für die Übernahme aus einem Vorsystem, auch als Probelauf. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `import_run_current` | lesend | atrion Administrator | Ob diese Instanz schon durch einen Import gefüllt wurde und durch welchen. ([REST](../../api/referenz/import/import_run_current.md)) |
| `import_run_finish` | schreibend | atrion Administrator | Schliesst den Import nach dem letzten Datensatz ab, mit der Anzahl erstellter Datensätze. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lesend | atrion Administrator | Liest einen Import über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_search` | lesend | atrion Administrator | Sucht Importläufe nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | schreibend | atrion Administrator | Meldet den Import dieser Instanz vor dem ersten Datensatz an. ([REST](../../api/referenz/import/import_run_start.md)) |
