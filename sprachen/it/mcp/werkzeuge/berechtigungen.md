---
description: "Strumenti MCP di atrion per Amministrazioni, team e utenti: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Amministrazioni, team e utenti

Amministrazioni, team e quali persone lavorano per quale amministrazione (app Autorizzazioni). I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `management_unit_archive` | scrittura | atrion Administrator | Archivia un'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | scrittura | atrion Administrator | Crea un'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lettura | atrion User | Legge un'amministrazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lettura | atrion User | Cerca le amministrazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | scrittura | atrion Administrator | Modifica campi dell'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | scrittura | atrion Administrator | Archivia un team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_attach` | scrittura | atrion User | Assegna un team a un mandato o a un'amministrazione: i suoi membri vedono il mandato o tutti i mandati dell'amministrazione. ([REST](../../api/referenz/berechtigungen/team_attach.md)) |
| `team_create` | scrittura | atrion Administrator | Crea un team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_detach` | scrittura | atrion User | Rimuove un team da un mandato o da un'amministrazione: i suoi membri non lo vedono più, a meno che un altro team o un'altra assegnazione lo permetta. ([REST](../../api/referenz/berechtigungen/team_detach.md)) |
| `team_read` | lettura | atrion User | Legge un team tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_restore` | scrittura | atrion Administrator | Ripristina un team archiviato: i suoi membri vedono di nuovo i mandati a cui è assegnato. ([REST](../../api/referenz/berechtigungen/team_restore.md)) |
| `team_search` | lettura | atrion User | Cerca i team per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | scrittura | atrion Administrator | Modifica campi del team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `team_member_create` | scrittura | atrion Administrator | Aggiunge un membro a un team. ([REST](../../api/referenz/berechtigungen/team_member_create.md)) |
| `team_member_read` | lettura | atrion User | Legge un membro del team tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/berechtigungen/team_member_read.md)) |
| `team_member_remove` | scrittura | atrion Administrator | Toglie una persona da un team: l'accesso ai mandati del team termina subito, a meno che un altro team lo dia. ([REST](../../api/referenz/berechtigungen/team_member_remove.md)) |
| `team_member_search` | lettura | atrion User | Cerca i membri dei team per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/team_member_search.md)) |
| `team_member_update` | scrittura | atrion Administrator | Modifica i campi di un membro del team. ([REST](../../api/referenz/berechtigungen/team_member_update.md)) |
| `atrion_user_read` | lettura | atrion Administrator | Legge un utente tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lettura | atrion Administrator | Cerca gli utenti atrion per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
