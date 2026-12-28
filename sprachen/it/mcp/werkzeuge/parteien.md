---
description: "Strumenti MCP di atrion per Parti e appartenenze: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parti e appartenenze

Parti (persona, azienda, comunione) e i loro membri con ruolo e quota. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `party_archive` | scrittura | atrion User | Archivia una parte. ([REST](../../api/referenz/parteien/party_archive.md)) |
| `party_create` | scrittura | atrion User | Crea una parte. ([REST](../../api/referenz/parteien/party_create.md)) |
| `party_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una parte registrata per errore: solo finché nessun mandato, contratto, garanzia locativa o immobile vi rinvia, con le sue appartenenze e l'indirizzo di una comunione. ([REST](../../api/referenz/parteien/party_delete_mistake.md)) |
| `party_find_duplicates` | lettura | atrion User | Trova i possibili duplicati prima della creazione: contatti per nome normalizzato con NPA, data di nascita o IDI, e comunioni con gli stessi membri. ([REST](../../api/referenz/parteien/party_find_duplicates.md)) |
| `party_move` | scrittura | atrion User | Trasferisce una parte a un nuovo indirizzo a partire da una data. ([REST](../../api/referenz/parteien/party_move.md)) |
| `party_read` | lettura | atrion User | Legge una parte tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/parteien/party_read.md)) |
| `party_search` | lettura | atrion User | Cerca le parti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/parteien/party_search.md)) |
| `party_update` | scrittura | atrion User | Modifica campi della parte. ([REST](../../api/referenz/parteien/party_update.md)) |
| `membership_correct` | scrittura | atrion User | Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria. ([REST](../../api/referenz/parteien/membership_correct.md)) |
| `membership_create` | scrittura | atrion User | Crea un'appartenenza. ([REST](../../api/referenz/parteien/membership_create.md)) |
| `membership_end` | scrittura | atrion User | Termina un'appartenenza a una data con un motivo, facoltativamente con un successore. ([REST](../../api/referenz/parteien/membership_end.md)) |
| `membership_read` | lettura | atrion User | Legge un'appartenenza tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/parteien/membership_read.md)) |
| `membership_search` | lettura | atrion User | Cerca le appartenenze per filtro, testo libero e ordinamento. ([REST](../../api/referenz/parteien/membership_search.md)) |
