---
description: "Strumenti MCP di atrion per Mandati: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandati

Creare, cercare e modificare mandati e accompagnarli lungo il loro ciclo di vita. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `mandate_activate` | scrittura | atrion Administrator | Attiva un mandato in bozza dopo aver verificato i suoi dati di base (nome, indirizzo, inizio). ([REST](../../api/referenz/mandate/mandate_activate.md)) |
| `mandate_archive` | scrittura | atrion Administrator | Archivia un mandato. ([REST](../../api/referenz/mandate/mandate_archive.md)) |
| `mandate_create` | scrittura | atrion User | Crea un mandato. ([REST](../../api/referenz/mandate/mandate_create.md)) |
| `mandate_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un mandato registrato per errore: solo una bozza senza immobili né documenti; la sua azienda resta, archiviata. ([REST](../../api/referenz/mandate/mandate_delete_mistake.md)) |
| `mandate_reactivate` | scrittura | atrion Administrator | Ritira una disdetta, o riporta attivo un mandato archiviato. ([REST](../../api/referenz/mandate/mandate_reactivate.md)) |
| `mandate_read` | lettura | atrion User | Legge un mandato tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mandate/mandate_read.md)) |
| `mandate_request_activation` | scrittura | atrion User | Chiede agli amministratori responsabili dei suoi team, altrimenti a tutti, di verificare e attivare un mandato in bozza: un'attività per ciascuno. ([REST](../../api/referenz/mandate/mandate_request_activation.md)) |
| `mandate_search` | lettura | atrion User | Cerca i mandati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mandate/mandate_search.md)) |
| `mandate_terminate` | scrittura | atrion Administrator | Disdice un mandato attivo per date_end, l'ultimo giorno della sua amministrazione. ([REST](../../api/referenz/mandate/mandate_terminate.md)) |
| `mandate_update` | scrittura | atrion User | Modifica campi del mandato. ([REST](../../api/referenz/mandate/mandate_update.md)) |
