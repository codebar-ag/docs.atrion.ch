---
description: "Strumenti MCP di atrion per Qualità dei dati: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Qualità dei dati

Eseguire i controlli dei dati e leggere, accettare o scartare i loro risultati. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `quality_check_read` | lettura | atrion Administrator | Legge un controllo dei dati tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/datenqualitaet/quality_check_read.md)) |
| `quality_check_run` | scrittura | atrion Administrator | Esegue un controllo dei dati, anche disattivato. ([REST](../../api/referenz/datenqualitaet/quality_check_run.md)) |
| `quality_check_search` | lettura | atrion Administrator | Cerca i controlli dei dati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/datenqualitaet/quality_check_search.md)) |
| `quality_check_update` | scrittura | atrion Administrator | Modifica campi del controllo dei dati. ([REST](../../api/referenz/datenqualitaet/quality_check_update.md)) |
| `quality_finding_apply` | scrittura | atrion User | Accetta la proposta di un risultato il cui next_step è apply, tramite l'operazione che userebbe una persona (per es. contact.update), e chiude il risultato. ([REST](../../api/referenz/datenqualitaet/quality_finding_apply.md)) |
| `quality_finding_ignore` | scrittura | atrion User | Scarta un risultato attivo: resta fuori dall'elenco aperto finché un'esecuzione lo trova con gli stessi fatti. ([REST](../../api/referenz/datenqualitaet/quality_finding_ignore.md)) |
| `quality_finding_read` | lettura | atrion User | Legge un risultato di un controllo dei dati tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/datenqualitaet/quality_finding_read.md)) |
| `quality_finding_reopen` | scrittura | atrion User | Riattiva un risultato scartato. ([REST](../../api/referenz/datenqualitaet/quality_finding_reopen.md)) |
| `quality_finding_search` | lettura | atrion User | Cerca i risultati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/datenqualitaet/quality_finding_search.md)) |
