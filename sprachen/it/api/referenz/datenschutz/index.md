---
description: "Riferimento dell'API di atrion: Protezione dei dati. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Protezione dei dati

Registrare, verificare, evadere e chiudere le richieste delle persone interessate.

<div class="atrion-karten" markdown>
[**privacy_request_search** `GET /privacy_requests` Cerca le richieste di protezione dei dati per filtro, testo libero e ordinamento.](privacy_request_search.md)
[**privacy_request_create** `POST /privacy_requests` Crea una richiesta di protezione dei dati.](privacy_request_create.md)
[**privacy_request_read** `GET /privacy_requests/{id}` Legge una richiesta di protezione dei dati tramite il suo id, con tutti i campi che l'API mostra.](privacy_request_read.md)
[**privacy_request_update** `PATCH /privacy_requests/{id}` Modifica campi della richiesta di protezione dei dati.](privacy_request_update.md)
[**privacy_request_archive** `POST /privacy_requests/{id}/archive` Archivia una richiesta di protezione dei dati.](privacy_request_archive.md)
[**privacy_request_complete** `POST /privacy_requests/{id}/complete` Chiude una richiesta una volta inviata la risposta.](privacy_request_complete.md)
[**privacy_request_delete_mistake** `POST /privacy_requests/{id}/delete_mistake` Elimina definitivamente una richiesta sulla protezione dei dati registrata per errore: solo finché non ha ricevuto risposta.](privacy_request_delete_mistake.md)
[**privacy_request_refuse** `POST /privacy_requests/{id}/refuse` Rifiuta una richiesta aperta con un motivo, per esempio senza prova dell'identità.](privacy_request_refuse.md)
[**privacy_request_verify_identity** `POST /privacy_requests/{id}/verify_identity` Registra come è stata verificata l'identità della persona.](privacy_request_verify_identity.md)
</div>
