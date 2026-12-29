---
description: "Strumenti MCP di atrion per Importazione: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Importazione

L'importazione di un'istanza con inizio e fine e chiamate cumulative fino a 500 operazioni, per esempio per la migrazione da un sistema precedente, anche come esecuzione di prova. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `import_run_current` | lettura | atrion Administrator | Se questa istanza è già stata riempita da un'importazione, e da quale. ([REST](../../api/referenz/import/import_run_current.md)) |
| `import_run_finish` | scrittura | atrion Administrator | Chiude l'importazione dopo l'ultimo record, con il numero di record creati. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lettura | atrion Administrator | Legge un'importazione tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_search` | lettura | atrion Administrator | Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | scrittura | atrion Administrator | Annuncia l'importazione di questa istanza prima del primo record. ([REST](../../api/referenz/import/import_run_start.md)) |
