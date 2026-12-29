---
description: "Riferimento dell'API di atrion: Qualità dei dati. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Qualità dei dati

Eseguire i controlli dei dati e leggere, accettare o scartare i loro risultati.

<div class="atrion-karten" markdown>
[**quality_check_search** `GET /quality_checks` Cerca i controlli dei dati per filtro, testo libero e ordinamento.](quality_check_search.md)
[**quality_check_read** `GET /quality_checks/{id}` Legge un controllo dei dati tramite il suo id, con tutti i campi mostrati dall'API.](quality_check_read.md)
[**quality_check_update** `PATCH /quality_checks/{id}` Modifica campi del controllo dei dati.](quality_check_update.md)
[**quality_check_run** `POST /quality_checks/{id}/run` Esegue un controllo dei dati, anche disattivato.](quality_check_run.md)
[**quality_finding_search** `GET /quality_findings` Cerca i risultati per filtro, testo libero e ordinamento.](quality_finding_search.md)
[**quality_finding_read** `GET /quality_findings/{id}` Legge un risultato di un controllo dei dati tramite il suo id, con tutti i campi mostrati dall'API.](quality_finding_read.md)
[**quality_finding_apply** `POST /quality_findings/{id}/apply` Accetta la proposta di un risultato il cui next_step è apply, tramite l'operazione che userebbe una persona (per es. contact.update), e chiude il risultato.](quality_finding_apply.md)
[**quality_finding_ignore** `POST /quality_findings/{id}/ignore` Scarta un risultato attivo: resta fuori dall'elenco aperto finché un'esecuzione lo trova con gli stessi fatti.](quality_finding_ignore.md)
[**quality_finding_reopen** `POST /quality_findings/{id}/reopen` Riattiva un risultato scartato.](quality_finding_reopen.md)
</div>
