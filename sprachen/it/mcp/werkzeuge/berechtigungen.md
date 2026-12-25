---
description: "Strumenti MCP di atrion per Amministrazioni, team e utenti: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Amministrazioni, team e utenti

Amministrazioni, team e quali persone lavorano per quale amministrazione (Amministrazione di sistema › Accesso). I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `management_unit_archive` | scrittura | atrion Administrator | Archivia un'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_archive.md)) |
| `management_unit_create` | scrittura | atrion Administrator | Crea un'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_create.md)) |
| `management_unit_read` | lettura | atrion User | Legge un'amministrazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/management_unit_read.md)) |
| `management_unit_search` | lettura | atrion User | Cerca le amministrazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/management_unit_search.md)) |
| `management_unit_update` | scrittura | atrion Administrator | Modifica campi dell'amministrazione. ([REST](../../api/referenz/berechtigungen/management_unit_update.md)) |
| `team_archive` | scrittura | atrion Administrator | Archivia un team. ([REST](../../api/referenz/berechtigungen/team_archive.md)) |
| `team_create` | scrittura | atrion Administrator | Crea un team. ([REST](../../api/referenz/berechtigungen/team_create.md)) |
| `team_read` | lettura | atrion User | Legge un team tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/team_read.md)) |
| `team_search` | lettura | atrion User | Cerca i team per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/team_search.md)) |
| `team_update` | scrittura | atrion Administrator | Modifica campi del team. ([REST](../../api/referenz/berechtigungen/team_update.md)) |
| `atrion_user_read` | lettura | atrion Administrator | Legge un utente tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/berechtigungen/atrion_user_read.md)) |
| `atrion_user_search` | lettura | atrion Administrator | Cerca gli utenti atrion per filtro, testo libero e ordinamento. ([REST](../../api/referenz/berechtigungen/atrion_user_search.md)) |
| `atrion_user_update` | scrittura | atrion Administrator | Modifica campi dell'utente. ([REST](../../api/referenz/berechtigungen/atrion_user_update.md)) |
