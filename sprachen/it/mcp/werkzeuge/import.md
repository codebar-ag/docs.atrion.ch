---
description: "Strumenti MCP di atrion per Importazione: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Importazione

Importazioni per la migrazione da un sistema precedente e chiamate cumulative. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `import_run_finish` | scrittura | atrion User | Conclude un'esecuzione di importazione in corso e salva il suo rapporto: conteggi per tipo di dati, nessun dato personale. ([REST](../../api/referenz/import/import_run_finish.md)) |
| `import_run_read` | lettura | atrion User | Legge un'esecuzione di importazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/import/import_run_read.md)) |
| `import_run_revert` | scrittura | atrion Administrator | Elimina i record creati da un'esecuzione di importazione (appartenenze, mandati con la loro società, parti, impostazioni, comunicazioni, conti bancari, indirizzi, contatti), in ordine di caricamento inverso. ([REST](../../api/referenz/import/import_run_revert.md)) |
| `import_run_search` | lettura | atrion User | Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento. ([REST](../../api/referenz/import/import_run_search.md)) |
| `import_run_start` | scrittura | atrion User | Avvia un'esecuzione dell'importatore atrion e restituisce il suo id. ([REST](../../api/referenz/import/import_run_start.md)) |
| `data_go_live` | scrittura | atrion Administrator | Conclude la ripresa dei dati precedenti: una sola volta e in modo irreversibile. ([REST](../../api/referenz/import/data_go_live.md)) |
| `data_reset` | scrittura | atrion Administrator | Elimina tutti i dati aziendali di atrion prima della messa in produzione: appartenenze, mandati con la loro società, parti, contatti con indirizzi, comunicazioni e conti bancari, nonché le amministrazioni e i rami portati dall'importazione. ([REST](../../api/referenz/import/data_reset.md)) |
| `data_status` | lettura | atrion User | Indica se atrion è in produzione (data.go_live eseguito) e da quando; prima i dati possono essere reimpostati. ([REST](../../api/referenz/import/data_status.md)) |
