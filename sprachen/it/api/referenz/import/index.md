---
description: "Riferimento dell'API di atrion: Importazione. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Importazione

Importazioni per la migrazione da un sistema precedente e chiamate cumulative.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento.](import_run_search.md)
[**import_run_read** `GET /import_runs/{id}` Legge un'esecuzione di importazione tramite il suo id, con tutti i campi che l'API mostra.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Conclude un'esecuzione di importazione in corso e salva il suo rapporto: conteggi per tipo di dati, nessun dato personale.](import_run_finish.md)
[**import_run_revert** `POST /import_runs/{id}/revert` Elimina i record creati da un'esecuzione di importazione (appartenenze, mandati con la loro società, parti, impostazioni, comunicazioni, conti bancari, indirizzi, contatti), in ordine di caricamento inverso.](import_run_revert.md)
[**import_run_start** `POST /op/import_run.start` Avvia un'esecuzione dell'importatore atrion e restituisce il suo id.](import_run_start.md)
[**batch** `POST /batch` Eseguire fino a 500 operazioni](batch.md)
[**data_go_live** `POST /op/data.go_live` Conclude la ripresa dei dati precedenti: una sola volta e in modo irreversibile.](data_go_live.md)
[**data_reset** `POST /op/data.reset` Elimina tutti i dati aziendali di atrion prima della messa in produzione: appartenenze, mandati con la loro società, parti, contatti con indirizzi, comunicazioni e conti bancari, nonché le amministrazioni e i rami portati dall'importazione.](data_reset.md)
[**data_status** `POST /op/data.status` Indica se atrion è in produzione (data.go_live eseguito) e da quando; prima i dati possono essere reimpostati.](data_status.md)
</div>
