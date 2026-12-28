---
description: "Riferimento dell'API di atrion: Importazione. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Importazione

L'importazione di un'istanza con inizio e fine e chiamate cumulative fino a 500 operazioni, per esempio per la migrazione da un sistema precedente, anche come esecuzione di prova.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento.](import_run_search.md)
[**import_run_current** `POST /import_runs/current` Se questa istanza è già stata riempita da un'importazione, e da quale.](import_run_current.md)
[**import_run_start** `POST /import_runs/start` Annuncia l'importazione di questa istanza prima del primo record.](import_run_start.md)
[**import_run_read** `GET /import_runs/{id}` Legge un'importazione tramite il suo id, con tutti i campi mostrati dall'API.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Chiude l'importazione dopo l'ultimo record, con il numero di record creati.](import_run_finish.md)
[**batch** `POST /batch` Eseguire fino a 500 operazioni](batch.md)
</div>
