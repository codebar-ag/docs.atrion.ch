---
description: "Riferimento dell'API di atrion: Mandati. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mandati

Creare, cercare e modificare mandati e accompagnarli lungo il loro ciclo di vita.

<div class="atrion-karten" markdown>
[**mandate_search** `GET /mandates` Cerca i mandati per filtro, testo libero e ordinamento.](mandate_search.md)
[**mandate_create** `POST /mandates` Crea un mandato.](mandate_create.md)
[**mandate_read** `GET /mandates/{id}` Legge un mandato tramite il suo id, con tutti i campi che l'API mostra.](mandate_read.md)
[**mandate_update** `PATCH /mandates/{id}` Modifica campi del mandato.](mandate_update.md)
[**mandate_activate** `POST /mandates/{id}/activate` Attiva un mandato in bozza dopo aver verificato i suoi dati di base (nome, indirizzo, inizio).](mandate_activate.md)
[**mandate_archive** `POST /mandates/{id}/archive` Archivia un mandato.](mandate_archive.md)
[**mandate_delete_mistake** `POST /mandates/{id}/delete_mistake` Elimina definitivamente un mandato registrato per errore: solo una bozza senza immobili né documenti; la sua azienda resta, archiviata.](mandate_delete_mistake.md)
[**mandate_reactivate** `POST /mandates/{id}/reactivate` Ritira una disdetta, o riporta attivo un mandato archiviato.](mandate_reactivate.md)
[**mandate_request_activation** `POST /mandates/{id}/request_activation` Chiede agli amministratori responsabili dei suoi team, altrimenti a tutti, di verificare e attivare un mandato in bozza: un'attività per ciascuno.](mandate_request_activation.md)
[**mandate_terminate** `POST /mandates/{id}/terminate` Disdice un mandato attivo per date_end, l'ultimo giorno della sua amministrazione.](mandate_terminate.md)
</div>
