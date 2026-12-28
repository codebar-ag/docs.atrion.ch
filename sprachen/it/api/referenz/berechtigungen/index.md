---
description: "Riferimento dell'API di atrion: Amministrazioni, team e utenti. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Amministrazioni, team e utenti

Amministrazioni, team e quali persone lavorano per quale amministrazione (app Autorizzazioni).

<div class="atrion-karten" markdown>
[**management_unit_search** `GET /management_units` Cerca le amministrazioni per filtro, testo libero e ordinamento.](management_unit_search.md)
[**management_unit_create** `POST /management_units` Crea un'amministrazione.](management_unit_create.md)
[**management_unit_read** `GET /management_units/{id}` Legge un'amministrazione tramite il suo id, con tutti i campi che l'API mostra.](management_unit_read.md)
[**management_unit_update** `PATCH /management_units/{id}` Modifica campi dell'amministrazione.](management_unit_update.md)
[**management_unit_archive** `POST /management_units/{id}/archive` Archivia un'amministrazione.](management_unit_archive.md)
[**team_search** `GET /teams` Cerca i team per filtro, testo libero e ordinamento.](team_search.md)
[**team_create** `POST /teams` Crea un team.](team_create.md)
[**team_read** `GET /teams/{id}` Legge un team tramite il suo id, con tutti i campi che l'API mostra.](team_read.md)
[**team_update** `PATCH /teams/{id}` Modifica campi del team.](team_update.md)
[**team_archive** `POST /teams/{id}/archive` Archivia un team.](team_archive.md)
[**team_attach** `POST /teams/{id}/attach` Assegna un team a un mandato o a un'amministrazione: i suoi membri vedono il mandato o tutti i mandati dell'amministrazione.](team_attach.md)
[**team_detach** `POST /teams/{id}/detach` Rimuove un team da un mandato o da un'amministrazione: i suoi membri non lo vedono più, a meno che un altro team o un'altra assegnazione lo permetta.](team_detach.md)
[**team_restore** `POST /teams/{id}/restore` Ripristina un team archiviato: i suoi membri vedono di nuovo i mandati a cui è assegnato.](team_restore.md)
[**team_member_search** `GET /team_members` Cerca i membri dei team per filtro, testo libero e ordinamento.](team_member_search.md)
[**team_member_create** `POST /team_members` Aggiunge un membro a un team.](team_member_create.md)
[**team_member_read** `GET /team_members/{id}` Legge un membro del team tramite il suo id, con tutti i campi mostrati dall'API.](team_member_read.md)
[**team_member_update** `PATCH /team_members/{id}` Modifica i campi di un membro del team.](team_member_update.md)
[**team_member_remove** `POST /team_members/{id}/remove` Toglie una persona da un team: l'accesso ai mandati del team termina subito, a meno che un altro team lo dia.](team_member_remove.md)
[**atrion_user_search** `GET /atrion_users` Cerca gli utenti atrion per filtro, testo libero e ordinamento.](atrion_user_search.md)
[**atrion_user_read** `GET /atrion_users/{id}` Legge un utente tramite il suo id, con tutti i campi che l'API mostra.](atrion_user_read.md)
</div>
