---
description: "Riferimento dell'API di atrion: Parti e appartenenze. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Parti e appartenenze

Parti (persona, azienda, comunione) e i loro membri con ruolo e quota.

<div class="atrion-karten" markdown>
[**party_find_duplicates** `POST /op/party.find_duplicates` Trova i possibili duplicati prima della creazione: contatti per nome normalizzato con NPA, data di nascita o IDI, e comunioni con gli stessi membri.](party_find_duplicates.md)
[**party_search** `GET /parties` Cerca le parti per filtro, testo libero e ordinamento.](party_search.md)
[**party_create** `POST /parties` Crea una parte.](party_create.md)
[**party_read** `GET /parties/{id}` Legge una parte tramite il suo id, con tutti i campi che l'API mostra.](party_read.md)
[**party_update** `PATCH /parties/{id}` Modifica campi della parte.](party_update.md)
[**party_archive** `POST /parties/{id}/archive` Archivia una parte.](party_archive.md)
[**party_delete_mistake** `POST /parties/{id}/delete_mistake` Elimina definitivamente una parte registrata per errore: solo finché nessun mandato, contratto, garanzia locativa o immobile vi rinvia, con le sue appartenenze e l'indirizzo di una comunione.](party_delete_mistake.md)
[**party_move** `POST /parties/{id}/move` Trasferisce una parte a un nuovo indirizzo a partire da una data.](party_move.md)
[**membership_search** `GET /memberships` Cerca le appartenenze per filtro, testo libero e ordinamento.](membership_search.md)
[**membership_create** `POST /memberships` Crea un'appartenenza.](membership_create.md)
[**membership_read** `GET /memberships/{id}` Legge un'appartenenza tramite il suo id, con tutti i campi che l'API mostra.](membership_read.md)
[**membership_correct** `POST /memberships/{id}/correct` Corregge a posteriori date, quota o ruolo di un'appartenenza, con una nota obbligatoria.](membership_correct.md)
[**membership_end** `POST /memberships/{id}/end` Termina un'appartenenza a una data con un motivo, facoltativamente con un successore.](membership_end.md)
</div>
