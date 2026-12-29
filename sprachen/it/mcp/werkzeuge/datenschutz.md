---
description: "Strumenti MCP di atrion per Protezione dei dati: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Protezione dei dati

Registrare, verificare, evadere e chiudere le richieste delle persone interessate. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `privacy_request_archive` | scrittura | atrion_privacy.group_person_export | Archivia una richiesta di protezione dei dati. ([REST](../../api/referenz/datenschutz/privacy_request_archive.md)) |
| `privacy_request_complete` | scrittura | atrion_privacy.group_person_export | Chiude una richiesta una volta inviata la risposta. ([REST](../../api/referenz/datenschutz/privacy_request_complete.md)) |
| `privacy_request_create` | scrittura | atrion_privacy.group_person_export | Crea una richiesta di protezione dei dati. ([REST](../../api/referenz/datenschutz/privacy_request_create.md)) |
| `privacy_request_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una richiesta sulla protezione dei dati registrata per errore: solo finché non ha ricevuto risposta. ([REST](../../api/referenz/datenschutz/privacy_request_delete_mistake.md)) |
| `privacy_request_read` | lettura | atrion_privacy.group_person_export | Legge una richiesta di protezione dei dati tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/datenschutz/privacy_request_read.md)) |
| `privacy_request_refuse` | scrittura | atrion_privacy.group_person_export | Rifiuta una richiesta aperta con un motivo, per esempio senza prova dell'identità. ([REST](../../api/referenz/datenschutz/privacy_request_refuse.md)) |
| `privacy_request_search` | lettura | atrion_privacy.group_person_export | Cerca le richieste di protezione dei dati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/datenschutz/privacy_request_search.md)) |
| `privacy_request_update` | scrittura | atrion_privacy.group_person_export | Modifica campi della richiesta di protezione dei dati. ([REST](../../api/referenz/datenschutz/privacy_request_update.md)) |
| `privacy_request_verify_identity` | scrittura | atrion_privacy.group_person_export | Registra come è stata verificata l'identità della persona. ([REST](../../api/referenz/datenschutz/privacy_request_verify_identity.md)) |
